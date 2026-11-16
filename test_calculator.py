import pytest
from calculator import topla, cix, bol

def test_topla():
    assert topla(2, 3) == 5
    assert topla(-1, 1) == 0

def test_cix():
    assert cix(10, 4) == 6

def test_bol():
    assert bol(10, 2) == 5
    with pytest.raises(ValueError):
        bol(10, 0)