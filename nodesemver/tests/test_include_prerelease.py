# -*- coding:utf-8 -*-
"""include_prerelease only decides whether prereleases may match a range.

It must not change how two versions compare: `1.0.0-rc1` is still lower than `1.0.0`.
Expected values come from node-semver (7.6.3) run with `includePrerelease: true`.
"""
import pytest

#  version, range, satisfies(..., include_prerelease=True)
cases = [
    ("1.0.0-rc1", ">=1.0.0", False),
    ("1.0.0-rc1", "^1.0.0", False),
    ("1.0.0-rc1", "~1.0.0", False),
    ("1.0.0-rc1", ">1.0.0-alpha", True),
    ("1.0.0-rc1", "<1.0.0", True),
    ("1.0.0-rc1", "1.x", True),
    ("1.0.0-beta", "1.x", True),
    # the upper bound of a range excludes the prereleases of the next version
    ("2.0.0-alpha", "^1.0.0", False),
    ("2.0.0-alpha", "~1.2.3", False),
    ("1.3.0-alpha", "~1.2.3", False),
    ("0.0.2-alpha", "^0.0.1", False),
    # a caret range on a full 0.x version still starts at that version (node-semver 7.8.3)
    ("0.0.3-alpha", "^0.0.3", False),
    ("0.2.3-alpha", "^0.2.3", False),
    ("0.2.4-alpha", "^0.2.3", True),
    ("0.2.0-alpha", "^0.2", True),
    # a tilde range without a patch starts at the lowest prerelease, like an x-range (node-semver 7.8.5)
    ("1.1.0-a", "~1.1", True),
    ("2.0.0-pre.0", "~2", True),
    ("2.0.0-pre.0", "~2.x", True),
    ("1.2.3-alpha", "~1.2.3", False),
    # hyphen ranges start at the lowest prerelease of the first version
    ("1.0.0-rc1", "1.0.0 - 2.0.0", True),
    ("1.2.4-rc", "1.2.3 - 1.2.4", True),
]


@pytest.mark.parametrize("version, range_, expect", cases)
def test_satisfies(version, range_, expect):
    from nodesemver import satisfies
    assert satisfies(version, range_, False, True) is expect


def test_it_does_not_change_the_default():
    from nodesemver import satisfies
    assert satisfies("1.0.0-rc1", "1.x", False, False) is False
    assert satisfies("1.0.0-rc1", "1.x") is False


def test_compare_ignores_the_option():
    from nodesemver import SemVer, compare
    assert SemVer("1.0.0-rc1", False, True).compare("1.0.0") == -1
    assert compare("1.0.0-rc1", "1.0.0", False) == -1


@pytest.mark.parametrize("func", ["min_satisfying", "max_satisfying"])
def test_the_release_beats_its_prerelease(func):
    import nodesemver
    versions = ["1.0.0", "1.0.0-rc1"]
    assert getattr(nodesemver, func)(versions, ">=1.0.0", False, True) == "1.0.0"


def test_a_range_built_without_the_option_still_honours_it():
    from nodesemver import make_range
    r = make_range("^1.0.0", False)
    assert r.test("1.0.0-rc1", include_prerelease=True) is False
    assert r.test("1.2.0-rc1", include_prerelease=True) is True


def test_a_range_object_is_rebuilt_when_the_option_differs():
    from nodesemver import make_range, satisfies, max_satisfying
    r = make_range("^1.0.0", False, True)
    assert satisfies("1.2.0-rc1", r, False, True) is True
    assert satisfies("1.2.0-rc1", r, False, False) is False
    assert max_satisfying(["1.2.0-rc1", "1.1.0"], r, False, False) == "1.1.0"


@pytest.mark.parametrize("lower", ["1.0.0", "1.0.0+build.7", "v1.0.0+build.7"])
def test_build_metadata_does_not_move_the_lower_bound_of_a_hyphen_range(lower):
    #  build metadata is ignored in comparisons. node-semver 7.6.3 differs:
    #  it returns False when the lower bound carries metadata
    from nodesemver import make_range, satisfies
    range_ = lower + " - 2.0.0"
    assert make_range(range_, False, True).range == ">=1.0.0-0 <2.0.1-0"
    assert satisfies("1.0.0-rc.1", range_, False, True) is True
    assert satisfies("1.0.0-rc.1", range_, False, False) is False
