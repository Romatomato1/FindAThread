from types import SimpleNamespace

from app import categorize_clothing


def label(description):
    """Stands in for a Google Vision API label annotation, which only needs
    a `.description` attribute for categorize_clothing's purposes."""
    return SimpleNamespace(description=description)


def test_identifies_top_from_exact_object_match():
    category, description = categorize_clothing(
        detected_words=["shirt"],
        labels=[label("sleeve"), label("collar")],
        color_name="Blue",
        gender="Male",
    )
    assert category == 0
    assert "Blue" in description
    assert "Male" in description


def test_identifies_bottom_from_exact_object_match():
    category, _ = categorize_clothing(
        detected_words=["jeans"],
        labels=[label("waist"), label("pocket")],
        color_name="Black",
        gender="Female",
    )
    assert category == 1


def test_identifies_head_from_exact_object_match():
    category, _ = categorize_clothing(
        detected_words=["beanie"],
        labels=[label("headwear")],
        color_name="Gray",
        gender="Unisex",
    )
    assert category == 2


def test_identifies_shoe_from_exact_object_match():
    category, _ = categorize_clothing(
        detected_words=["sneakers"],
        labels=[label("running shoes")],
        color_name="White",
        gender="Male",
    )
    assert category == 3


def test_falls_back_to_label_similarity_when_no_exact_object_match():
    # None of these detected "objects" exactly match a category's object
    # list, so the category is decided by Jaccard similarity between the
    # detected labels and each category's keyword set. All three labels here
    # are top-category keywords and appear in no other category's list.
    category, _ = categorize_clothing(
        detected_words=["clothing item"],
        labels=[label("collar"), label("button"), label("sleeve")],
        color_name="White",
        gender="Male",
    )
    assert category == 0
