import sys
sys.path[:0] = [".", "code"]

import pandas as pd
import pytest

from helpers import drop_exact_duplicates
from part_a import band, category, cluster


def test_band_edges():
    # Check the hour on each side of every boundary.
    assert band(10) == "Morning"
    assert band(11) == "Lunch"
    assert band(14) == "Lunch"
    assert band(15) == "Afternoon"
    assert band(18) == "Afternoon"
    assert band(19) == "Evening"


def test_cluster_merges_spellings():
    assert cluster("Andheri W") == "Andheri"
    assert cluster("Kormangala") == "Koramangala"
    assert cluster("White Field") == "Whitefield"
    assert cluster("HSR") == "HSR Layout"
    assert cluster("powai ") == "Powai"


def test_cluster_rejects_unknown_name():
    with pytest.raises(KeyError):
        cluster("Bandra")


def test_category_merges_spellings():
    assert category("Fruits and Vegetables") == "Fruits & Vegetables"
    assert category(" dairy & bread ") == "Dairy & Bread"


def test_duplicates_keep_first_copy():
    orders = pd.DataFrame({"order_id": [1, 2, 1], "items": [3, 4, 3]})
    result = drop_exact_duplicates(orders)
    assert list(result.index) == [0, 1]


def test_same_order_id_with_different_items_is_kept():
    orders = pd.DataFrame({"order_id": [1, 1], "items": [3, 4]})
    assert len(drop_exact_duplicates(orders)) == 2
