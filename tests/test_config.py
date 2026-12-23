import pytest

from ai_env_template.main import REQUIRED_KEYS, check_required_keys


def test_required_key_is_present(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    result = check_required_keys(REQUIRED_KEYS)
    assert result == "No missing keys"

def test_required_key_is_not_present(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(EnvironmentError, match="GEMINI_API_KEY"):
        check_required_keys(REQUIRED_KEYS)