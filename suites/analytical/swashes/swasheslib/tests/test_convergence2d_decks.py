"""The convergence-study decks must name the order-2 time scheme.

The engine's order-2 default changed from RK2 to HANCOCK (engine d6fd7262).
A deck that leaves the scheme out runs whatever the build defaults to, so two
engine builds compared on it differ by the time scheme as well as by the
change under study.
"""
import pytest

from swasheslib import convergence2d as cv


def _options(text):
    block = text.split("[2D_OPTIONS]", 1)[1].split("\n[", 1)[0]
    return dict(ln.split(None, 1) for ln in block.splitlines() if ln.strip())


@pytest.mark.parametrize("cid", sorted(cv.CASE_PLAN))
def test_order_2_deck_names_its_time_scheme(cid):
    _, text = cv.build_level(cid, "o2", cv.CASE_PLAN[cid]["levels"][0])
    opts = _options(text)
    assert opts["RECONSTRUCTION_ORDER"] == "2"
    assert opts["ORDER2_TIME_SCHEME"] == "HANCOCK"


@pytest.mark.parametrize("cid", sorted(cv.CASE_PLAN))
def test_order_1_deck_has_no_order_2_time_scheme(cid):
    _, text = cv.build_level(cid, "o1", cv.CASE_PLAN[cid]["levels"][0])
    opts = _options(text)
    assert opts["RECONSTRUCTION_ORDER"] == "1"
    assert "ORDER2_TIME_SCHEME" not in opts
