from datetime import date

from ingest import build_raw_key


def test_build_raw_key_uses_source_token_and_date():
    raw_key = build_raw_key("greenhouse", "stripe", date(2026, 11, 30))
    assert raw_key == "raw/greenhouse/stripe/2026-11-30.json"


def test_build_raw_key_zero_pads_month_and_day():
    #testing for zero padded dates 
    raw_key = build_raw_key("greenhouse", "instacart", date(2027, 1, 5))
    assert raw_key.endswith("2027-01-05.json")
