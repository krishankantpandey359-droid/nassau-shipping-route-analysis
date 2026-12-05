"""Streamlit dashboard smoke tests."""

from pathlib import Path

from streamlit.testing.v1 import AppTest


ROOT = Path(__file__).resolve().parents[1]


def test_dashboard_starts_and_preserves_source_data_warning():
    app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=60)

    assert not app.exception
    assert any(
        "NASSAU CANDY DISTRIBUTOR" in element.value
        for element in app.markdown
    )
    assert any(
        "Source-data warning" in element.value
        for element in app.warning
    )
