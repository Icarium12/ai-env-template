import pytest

from ai_env_template.main import check_required_keys
from ai_env_template.main import REQUIRED_KEYS


def test_required_key_is_present():
    result = check_required_keys(REQUIRED_KEYS)
    assert result == "No missing keys"

def test_required_key_is_not_present(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(EnvironmentError, match="GEMINI_API_KEY"):
        check_required_keys(REQUIRED_KEYS)