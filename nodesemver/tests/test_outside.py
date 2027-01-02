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
    from nodesemver import rtr, ltr
    assert rtr(version, range_, False) is False
    assert ltr(version, range_, False) is False


@pytest.mark.parametrize("range_, version", [
    ("1.x", "2.0.0-alpha"),
    ("2.x", "3.0.0-alpha"),
    ("^1.2.3", "2.0.0-alpha"),
    ("~1", "2.0.0-alpha"),
    ("^1.0.0-alpha", "2.0.0-alpha"),
])
def test_prerelease_of_upper_bound_is_greater(range_, version):
    from nodesemver import rtr, ltr
    assert rtr(version, range_, False) is True
    assert ltr(version, range_, False) is False


@pytest.mark.parametrize("range_", ["*", "", "1.1.2 || *"])
def test_star_range_with_prerelease_matches_node_semver(range_):
    from nodesemver import rtr, ltr
    assert ltr("2.3.0-alpha", range_, False) is True
    assert rtr("2.3.0-alpha", range_, False) is False
