"""Parts that company addresses have and homes rarely do."""

import pytest

from adres import parse


@pytest.mark.parametrize(
    ("text", "road", "rest"),
    [
        ("OSB 3. Cadde No:12 Selçuklu Konya", "3.", "OSB"),
        ("Konya OSB 3. Cadde No:12 Selçuklu", "3.", "OSB"),
        ("Dudullu OSB 2. Cad. No:7 Ümraniye İstanbul", "2.", "Dudullu OSB"),
        ("Organize Sanayi Bölgesi 7. Cad. No:14 Odunpazarı", "7.", "Organize Sanayi Bölgesi"),
        ("OSB Cad. No:4 Merkez/Bolu", "OSB", None),
        ("Organize Sanayi Cad. No:4 Nilüfer Bursa", "Organize Sanayi", None),
    ],
)
def test_an_industrial_zone_is_not_part_of_the_road(text, road, rest):
    address = parse(text)
    assert (address.avenue, address.rest) == (road, rest)


def test_a_neighbourhood_keeps_its_industrial_zone():
    address = parse("İkitelli OSB Mah. Süleyman Demirel Blv. No:5 Başakşehir/İstanbul")
    assert address.neighbourhood == "İkitelli OSB"


@pytest.mark.parametrize("label", ["PK:34710", "P.K. 34710", "PK 34710", "Posta Kodu: 34710"])
def test_a_labelled_postal_code(label):
    address = parse(f"Moda Cad. No:5 {label} Kadıköy")
    assert (address.postal_code, address.floor, address.rest) == ("34710", None, None)


def test_a_company_on_two_floors():
    address = parse("Uzun Sok. No:10-12 Kat:1-2 D:5 Ortahisar/Trabzon")
    assert (address.floor, address.apartment, address.rest) == ("1-2", "5", None)
    assert parse("Kat:5-34710 Kadıköy İstanbul").floor == "5"
