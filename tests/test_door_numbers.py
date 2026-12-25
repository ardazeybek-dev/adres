"""Door numbers with a letter or a range, and what must not join them."""

import pytest

from adres import parse


@pytest.mark.parametrize(
    ("text", "building_no", "apartment", "block", "postal_code"),
    [
        ("X Cad. No:8/A Şişli", "8/A", None, None, None),
        ("X Cad. No: 12 / b D:4 Şişli", "12/B", "4", None, None),
        ("X Cad. No:12-A Şişli", "12-A", None, None, None),
        ("X Cad. No:1-3 Şişli", "1-3", None, None, None),
        ("X Cad. No:8/A/5 Şişli", "8/A", "5", None, None),
        ("X Cad. No:12A-14B/7 Şişli", "12A-14B", "7", None, None),
        ("X Cad. 36/A Şişli", "36/A", None, None, None),
        ("X Cad. 36-38 Şişli", "36-38", None, None, None),
        ("X Cad. No:12/3 Şişli", "12", "3", None, None),
        ("X Cad. No:12/A Blok D:3 Şişli", "12", "3", "A", None),
        ("X Cad. No:5-34710 Kadıköy", "5", None, None, "34710"),
        ("X Cad. No:12 - Şişli", "12", None, None, None),
        ("X Cad. No:12/Şişli/İstanbul", "12", None, None, None),
    ],
)
def test_door_number(text, building_no, apartment, block, postal_code):
    a = parse(text)
    found = (a.building_no, a.apartment, a.block, a.postal_code, a.rest)
    assert found == (building_no, apartment, block, postal_code, None)
    assert a.province == "İstanbul"
