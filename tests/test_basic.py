import pytest
from env_check import EnvSpec, validate_env, ValidationError

def test_missing_env(tmp_path, monkeypatch):
    f = tmp_path / "req"
    f.write_text("FOO\nBAR:int\n")
    spec = EnvSpec.from_file(str(f))
    monkeypatch.delenv("FOO", raising=False)
    monkeypatch.delenv("BAR", raising=False)
    with pytest.raises(ValidationError) as exc:
        validate_env(spec)
    assert "Missing required env var: FOO" in str(exc.value)

def test_defaults_and_cast(monkeypatch, tmp_path):
    f = tmp_path / "req"
    f.write_text("PORT:int=8080\nALLOWED:list=one,two\nFLAG:bool=true\n")
    spec = EnvSpec.from_file(str(f))
    res = validate_env(spec, raise_on_error=False)
    assert res.ok
    assert res.parsed["PORT"] == 8080
    assert res.parsed["ALLOWED"] == ["one", "two"]
    assert res.parsed["FLAG"] is True
