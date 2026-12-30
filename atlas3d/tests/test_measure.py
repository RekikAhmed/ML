"""Le moteur de mesure donne-t-il la bonne réponse sur des formes dont le résultat est connu ?"""
import numpy as np
import pytest
import trimesh
import measure

try:
    import manifold3d  # noqa: F401
    BOOL = True
except ImportError:
    BOOL = False


@pytest.fixture(autouse=True)
def synth(monkeypatch):
    box = lambda c, s=(10, 10, 10): trimesh.creation.box(s).apply_translation(c)
    M = {"front": box((0, -20, 0)), "back": box((0, 20, 0)), "far": box((200, 0, 0)), "left": box((40, 0, 0)),
         "lateral": box((60, 0, 0)), "right": box((-40, 0, 0)), "rlat": box((-60, 0, 0)), "in": box((0, -20, 0), (4, 4, 4)),
         "shell": trimesh.util.concatenate([box((0, -20, 0), (40, 40, 40)), (lambda b: (b.invert(), b)[1])(box((0, -20, 0), (38, 38, 38)))]),
         "holed": trimesh.boolean.difference([box((0, 0, 0), (40, 40, 40)), box((0, 0, 0), (38, 38, 38)), box((20, 0, 0), (10, 14, 14))]) if BOOL else None,
         "touch": box((0, -9, 0)), "open": trimesh.Trimesh(*(lambda b: (b.vertices, b.faces[:-1]))(box((0, 0, 0))))}
    monkeypatch.setattr(measure, "mesh", lambda s, o: (np.array(M[o].vertices), np.array(M[o].faces)))
    for f in (measure.solid, measure.cloud, measure.tree, measure.filled, measure.is_shell):
        f.cache_clear()
    yield
    for f in (measure.solid, measure.cloud, measure.tree, measure.filled, measure.is_shell):
        f.cache_clear()


k = lambda n: ("synth", (n,))


def test_order_ap():
    r = measure.order(k("front"), k("back"), "posterior")
    assert measure.verdict_order(r) == "conforme" and r["centre"] == pytest.approx(40, abs=1) and r["gap"] == pytest.approx(30, abs=1)
    assert measure.verdict_order(measure.order(k("front"), k("back"), "anterior")) == "échec"


def test_no_overlap_is_not_a_pass():
    assert measure.verdict_order(measure.order(k("front"), k("far"), "posterior")) == "non concluant"


@pytest.mark.parametrize("a,b", [("left", "lateral"), ("right", "rlat")])
def test_lateral_depends_on_side(a, b):
    assert measure.verdict_order(measure.order(k(a), k(b), "lateral")) == "conforme"
    assert measure.verdict_order(measure.order(k(a), k(b), "medial")) == "échec"


def test_distance():
    assert measure.distance(k("front"), k("back"))[0] == pytest.approx(30, abs=0.5)
    assert measure.verdict_contact(1) == "conforme" and measure.verdict_contact(6) == "échec"


def test_closed():
    assert measure.closed(*k("front")) == (1, 1) and measure.closed(*k("open")) == (0, 1)
    assert measure.penetration(k("front"), k("open")) is None


def test_penetration():
    p = measure.penetration(k("in"), k("front"))
    assert p["share"] == pytest.approx(1, abs=0.01) and p["depth"] == pytest.approx(3, abs=0.3)  # 5 - 2
    assert measure.penetration(k("back"), k("front"))["depth"] == 0


def test_extent():
    e = measure.extent(*k("front"))
    assert e["height"] == pytest.approx(10) and e["volume"] == pytest.approx(1)


def test_shell_is_filled():
    """Une capsule creuse compte comme un organe plein : volume rempli, et un objet dans la cavité est une pénétration."""
    assert measure.is_shell(*k("shell")) and not measure.is_shell(*k("front"))
    assert measure.extent(*k("shell"))["volume"] == pytest.approx(64, rel=0.08)  # paroi seule : 9 cm3
    p = measure.penetration(k("in"), k("shell"))
    assert p["share"] == pytest.approx(1, abs=0.01) and p["depth"] == pytest.approx(20, abs=2)


@pytest.mark.skipif(not BOOL, reason="manifold3d absent")
def test_shell_with_an_opening_is_filled():
    """Cas du rein féminin : la capsule est ouverte au hile, paroi interne et externe forment une seule surface."""
    assert measure.is_shell(*k("holed"))
    assert measure.extent(*k("holed"))["volume"] == pytest.approx(64, rel=0.08)
