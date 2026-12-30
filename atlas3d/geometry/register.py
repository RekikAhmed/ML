"""Recalage de Z-Anatomy sur BodyParts3D (similitude : rotation, translation, échelle).

Calcul sur le squelette seul, erreur mesurée sur le squelette ET sur des organes non utilisés
pour le calcul. Écrit data/registration.json.
"""
import json
import numpy as np
from scipy.spatial import cKDTree
from common import ROOT, mesh

FIT = [("Hip bone.r", "right hip bone"), ("Hip bone.l", "left hip bone"), ("Vertebra L1", "first lumbar vertebra"),
       ("Vertebra L3", "third lumbar vertebra"), ("Vertebra L5", "fifth lumbar vertebra"), ("Vertebra T12", "twelfth thoracic vertebra")]
CHECK = [("Kidney.r", "right kidney"), ("Kidney.l", "left kidney"), ("Abdominal aorta", "abdominal aorta"), ("Inferior vena cava", "inferior vena cava"),
         ("Ureter.r", "right ureter"), ("Ureter.l", "left ureter"), ("Urinary bladder", "urinary bladder"), ("Prostate", "prostate"), ("Liver", "liver")]


def sub(P, n=6000):
    return P[np.random.default_rng(0).permutation(len(P))[:n]]


def procrustes(A, B):
    a, b = A.mean(0), B.mean(0); U, D, Vt = np.linalg.svd((B - b).T @ (A - a))
    E = np.diag([1, 1, np.sign(np.linalg.det(U @ Vt))]); R = U @ E @ Vt
    s = np.trace(np.diag(D) @ E) / ((A - a) ** 2).sum()
    return s, R, b - s * R @ a


def main():
    src = [sub(mesh("zanatomy", a)[0]) for a, _ in FIT]; dst = [mesh("bp3d", b)[0] for _, b in FIT]; T = [cKDTree(d) for d in dst]
    s, R, t = procrustes(np.array([x.mean(0) for x in src]), np.array([x.mean(0) for x in dst]))
    for _ in range(60):
        A, B = [], []
        for x, d, k in zip(src, dst, T):
            q = s * x @ R.T + t; e, i = k.query(q); m = e <= np.quantile(e, .9)
            A.append(x[m]); B.append(d[i[m]])
        s, R, t = procrustes(np.concatenate(A), np.concatenate(B))
    err = {}
    for use, L in (("calcul", FIT), ("contrôle", CHECK)):
        for a, b in L:
            try:
                P, Q = mesh("zanatomy", a)[0], mesh("bp3d", b)[0]
            except KeyError as x:
                print("absent", x); continue
            P = s * P @ R.T + t; e = np.concatenate([cKDTree(Q).query(P)[0], cKDTree(P).query(Q)[0]])
            err[b] = dict(use=use, median=round(float(np.median(e)), 2), p95=round(float(np.quantile(e, .95)), 2))
            print(use, b, err[b])
    ang = float(np.degrees(np.arccos((np.trace(R) - 1) / 2)))
    print("échelle", s, "rotation", ang, "translation", t)
    # compléter "conclusion" à la main après lecture des erreurs
    (ROOT / "data/registration.json").write_text(json.dumps({"zanatomy": dict(target="bp3d", method="similitude, plus proches points sur le squelette",
        scale=s, rotation=R.tolist(), translation=t.tolist(), rotationDegrees=round(ang, 3), errorsMm=err)}, ensure_ascii=False, indent=1))


main()
