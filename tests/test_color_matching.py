from app import get_nearest_basic_color


def test_matches_pure_red():
    assert get_nearest_basic_color("#FF0000") == "Red"


def test_matches_pure_black():
    assert get_nearest_basic_color("#000000") == "Black"


def test_works_without_hash_prefix():
    # (0,255,0) is an exact match for "Lime" in the basic-colors table, which
    # is distinct from the darker "Green" (0,128,0) — also exercises that the
    # function accepts hex codes with or without a leading '#'.
    assert get_nearest_basic_color("00FF00") == "Lime"


def test_finds_nearest_when_not_an_exact_match():
    # Firebrick (#B22222) is closer to Brown (165,42,42) than to Red or Maroon.
    assert get_nearest_basic_color("#B22222") == "Brown"
