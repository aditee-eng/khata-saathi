""".env loading: the one place a key can live outside the process's own environment."""

import os

from app.env import load_env


def test_a_missing_file_changes_nothing(tmp_path, monkeypatch):
    monkeypatch.delenv("KHATA_SOMETHING", raising=False)
    load_env(tmp_path / "nope.env")
    assert "KHATA_SOMETHING" not in os.environ


def test_values_are_read_and_empty_or_commented_ones_ignored(tmp_path, monkeypatch):
    for name in ("KHATA_A", "KHATA_B", "KHATA_C"):
        monkeypatch.delenv(name, raising=False)
    path = tmp_path / ".env"
    path.write_text(
        "# a comment\nKHATA_A = plain value \nKHATA_B=quoted\nKHATA_C=\n#KHATA_D=commented out\n",
        encoding="utf-8",
    )
    load_env(path)
    assert os.environ["KHATA_A"] == "plain value"
    assert os.environ["KHATA_B"] == "quoted"
    assert "KHATA_C" not in os.environ  # an empty value is not a value
    assert "KHATA_D" not in os.environ


def test_a_real_environment_variable_wins(tmp_path, monkeypatch):
    monkeypatch.setenv("KHATA_KEY", "from-the-shell")
    path = tmp_path / ".env"
    path.write_text("KHATA_KEY=from-the-file\n", encoding="utf-8")
    load_env(path)
    assert os.environ["KHATA_KEY"] == "from-the-shell"
