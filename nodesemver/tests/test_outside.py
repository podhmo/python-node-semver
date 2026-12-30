# -*- coding:utf-8 -*-
import pytest

# (range, version): version is greater than every version in the range
greater = [
    ("~1.2.2", "1.3.0"),
    ("~0.6.1-1", "0.7.1-1"),
    ("1.0.0 - 2.0.0", "2.0.1"),
    ("1.0.0", "1.0.1"),
    ("=1.0.0", "1.0.1"),
    ("<=2.0.0", "2.1.1"),
    ("<2.0.0", "2.0.0"),
    ("0.1.20 || 1.2.4", "1.2.5"),
    ("2.x.x", "3.0.0"),
    ("1.2.x || 2.x", "3.0.0"),
    ("^1.2.3", "2.0.0"),
]

# (range, version): version is less than every version in the range
less = [
    ("~1.2.2", "1.2.1"),
    ("~0.6.1-1", "0.6.1-0"),
    ("1.0.0 - 2.0.0", "0.0.1"),
    ("1.0.0", "0.0.0"),
    ("=1.0.0", "0.0.0"),
    (">=1.0.0", "0.1.0"),
    (">1.0.0", "1.0.0"),
    ("0.1.20 || 1.2.4", "0.1.5"),
    ("2.x.x", "1.0.0"),
    ("1.2.x || 2.x", "1.0.0"),
    ("^1.2.3", "1.2.2"),
]

# (range, version): version is neither greater nor less than the range
neither = [
    ("~1.2.2", "1.2.5"),
    ("*", "1.2.3"),
    ("", "1.0.0"),
    ("*", "1.2.3-beta"),
    ("1.x || 3.x", "2.0.0"),
    ("3.x || 1.x", "2.0.0"),
    ("1.0.0 || 3.0.0", "2.0.0"),
]


@pytest.mark.parametrize("range_, version", greater)
def test_rtr(range_, version):
    from nodesemver import rtr, ltr
    assert rtr(version, range_, False) is True
    assert ltr(version, range_, False) is False


@pytest.mark.parametrize("range_, version", less)
def test_ltr(range_, version):
    from nodesemver import rtr, ltr
    assert ltr(version, range_, False) is True
    assert rtr(version, range_, False) is False


@pytest.mark.parametrize("range_, version", neither)
def test_neither(range_, version):
    from nodesemver import rtr
    assert rtr(version, range_, False) is False


@pytest.mark.parametrize("range_, version", [case for case in neither if "||" in case[0]])
def test_between_alternatives(range_, version):
    from nodesemver import ltr
    assert ltr(version, range_, False) is False
