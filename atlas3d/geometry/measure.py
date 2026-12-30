"""Mesures géométriques entre structures. Tout est en mm, repère +X gauche, +Y postérieur, +Z crânial."""
from functools import lru_cache
import numpy as np
import trimesh
from scipy import ndimage
from scipy.spatial import cKDTree
from common import mesh

CELL = 2.0       # maille de projection
MIN_CELLS = 8    # recouvrement minimal pour conclure (environ 30 mm2)
AXIS = {"anterior": (1, -1), "posterior": (1, 1), "superior": (2, 1), "inferior": (2, -1)}


@lru_cache(None)
def solid(source, objects):
    """Réunion des objets, sommets confondus soudés."""
    P = [mesh(source, o) for o in objects]; n = np.cumsum([0] + [len(v) for v, _ in P])
    m = trimesh.Trimesh(np.concatenate([v for v, _ in P]),
                        np.concatenate([f + k for (_, f), k in zip(P, n)]), process=False)
    m.merge_vertices(digits_vertex=4)
    m.update_faces(m.nondegenerate_faces())
    return m


@lru_cache(None)
def cloud(source, objects):
    """Points de surface, tirage reproductible, environ 2 points par mm2."""
    m = solid(source, objects)
    k = int(np.clip(m.area * 2, 3000, 150000))
    return np.asarray(trimesh.sample.sample_surface(m, k, seed=1)[0])


@lru_cache(None)
def tree(source, objects):
    return cKDTree(cloud(source, objects))


def distance(a, b):
    """Distance minimale entre surfaces (échantillonnées, erreur < 1 mm) et point le plus proche."""
    A = cloud(*a); d, _ = tree(*b).query(A); i = int(d.argmin())
    return float(d[i]), A[i]


def _cells(P, axis):
    o = [k for k in range(3) if k != axis]
    key = np.floor(P[:, o] / CELL).astype("i8")
    code = (key[:, 0] + 100000) * 1000000 + key[:, 1] + 100000
    u, inv = np.unique(code, return_inverse=True)
    s = np.bincount(inv, P[:, axis]) / np.bincount(inv)
    lo = np.full(len(u), np.inf); hi = -lo
    np.minimum.at(lo, inv, P[:, axis]); np.maximum.at(hi, inv, P[:, axis])
    return u, s, lo, hi


def order(a, b, direction, near=None):
    """b est-il du côté `direction` de a, là où ils se recouvrent en projection ?

    Rend n (mailles communes), part (mailles conformes), écart médian des centres et des surfaces.
    near=(point, rayon) limite la mesure au voisinage d'un point.
    """
    A, B = cloud(*a), cloud(*b)
    if near is not None:
        A = A[np.linalg.norm(A - near[0], axis=1) < near[1]]; B = B[np.linalg.norm(B - near[0], axis=1) < near[1]]
    out = dict(n=0, share=None, centre=None, gap=None)
    if direction in AXIS:
        ax, s = AXIS[direction]
    else:  # médial / latéral : signe selon le côté de a
        ax = 0; s = np.sign(cloud(*a)[:, 0].mean()) * (1 if direction == "lateral" else -1)
    if not len(A) or not len(B):
        return out
    ua, ca, la, ha = _cells(A, ax); ub, cb, lb, hb = _cells(B, ax)
    _, i, j = np.intersect1d(ua, ub, return_indices=True)
    if len(i):
        d = (cb[j] - ca[i]) * s
        g = (lb[j] - ha[i]) if s > 0 else (la[i] - hb[j])
        out = dict(n=len(i), share=float((d > 0).mean()), centre=float(np.median(d)), gap=float(np.median(g)))
    return out


def verdict_order(r):
    if r["n"] < MIN_CELLS:
        return "non concluant"
    if r["share"] >= 0.9:
        return "conforme"
    return "échec" if r["share"] <= 0.5 else "non concluant"


def verdict_contact(d, ok=2.0, ko=5.0):
    return "conforme" if d <= ok else "échec" if d > ko else "non concluant"


def closed(source, objects):
    """(objets fermés, total)"""
    k = [solid(source, (o,)).is_watertight for o in objects]
    return sum(k), len(k)


PITCH = 1.5  # maille du volume rempli, mm


@lru_cache(64)
def filled(source, objects):
    """Volume rempli d'un maillage fermé : (grille booléenne, coin, volume cm3).

    Une cavité interne est comblée ; la moitié des mailles de surface est retirée du volume.
    """
    m = solid(source, objects); lo = m.bounds[0] - 2 * PITCH
    n = np.ceil((m.bounds[1] - lo) / PITCH).astype(int) + 3
    # points de surface assez denses pour une paroi étanche dans la grille
    P = np.concatenate([trimesh.sample.sample_surface(m, int(m.area / PITCH ** 2 * 25) + 1000, seed=1)[0], m.vertices])
    g = np.zeros(n, bool); g[tuple(np.floor((P - lo) / PITCH).astype(int).T)] = True
    # remplissage 3D, puis coupe par coupe dans les trois plans : un orifice (hile, col) ne vide pas l'organe
    f = ndimage.binary_fill_holes(g)
    for ax in range(3):
        st = np.zeros((3, 3, 3), bool); st[1, 1, 1] = True
        for o in {0, 1, 2} - {ax}:
            i = [1, 1, 1]; i[o] = slice(None); st[tuple(i)] = True
        f |= ndimage.binary_fill_holes(g, structure=st)
    return f, lo, float((f.sum() - g.sum() / 2) * PITCH ** 3 / 1000)


@lru_cache(None)
def is_shell(source, objects):
    """Vrai si le maillage fermé n'est qu'une paroi autour d'une cavité (capsule, organe creux)."""
    m = solid(source, objects)
    if not m.is_watertight or np.ptp(m.bounds, axis=0).min() < 15:
        return False
    g, _, v = filled(source, objects)
    if v <= 1.3 * abs(m.volume) / 1000:
        return False
    # une vraie cavité, et non un vaisseau fin élargi par la grille : au moins 9 mm de large
    P = np.concatenate([cloud(source, objects), m.vertices])
    w = np.zeros_like(g); w[tuple(np.floor((P - _) / PITCH).astype(int).T)] = True
    return bool(ndimage.distance_transform_edt(g & ~w).max() * PITCH >= 4.5)


def extent(source, objects):
    """Plus grande longueur (axe principal), hauteur z, volume cm3 si fermé."""
    m = solid(source, objects); v = m.vertices
    w = np.linalg.svd(v - v.mean(0), full_matrices=False)[2]
    L = np.ptp((v - v.mean(0)) @ w.T, axis=0)
    sh = is_shell(source, objects)
    vol = None if not m.is_watertight else filled(source, objects)[2] if sh else float(abs(m.volume) / 1000)
    return dict(length=float(L[0]), width=float(L[1]), thickness=float(L[2]), height=float(np.ptp(v[:, 2])), volume=vol, shell=sh)


def penetration(a, b, n=1500):
    """Profondeur maximale (mm) des points de a situés dans b. None si b n'est pas fermé."""
    m = solid(*b)
    if not m.is_watertight:
        return None
    P = cloud(*a); lo, hi = m.bounds
    P = P[((P > lo) & (P < hi)).all(1)]
    if not len(P):
        return dict(depth=0.0, share=0.0)
    total = len(cloud(*a)); f = len(P) / total
    P = P[np.random.default_rng(1).permutation(len(P))[:n]]
    if is_shell(*b):  # intérieur = volume rempli ; profondeur = distance à l'extérieur
        g, o, _ = filled(*b)
        d = ndimage.distance_transform_edt(g) * PITCH
        depth = np.maximum(d[tuple(np.floor((P - o) / PITCH).astype(int).T)] - PITCH, 0)
        return dict(depth=float(depth.max()), share=float((depth > 0).mean() * f))
    ins = m.contains(P)
    if not ins.any():
        return dict(depth=0.0, share=0.0)
    return dict(depth=float(tree(*b).query(P[ins])[0].max()), share=float(ins.mean() * f))
