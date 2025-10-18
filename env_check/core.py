import os
from types import SimpleNamespace
from typing import Any, Dict, Optional, Tuple, List

class ValidationError(Exception):
    def __init__(self, errors: List[str]):
        super().__init__("\n".join(errors))
        self.errors = errors
        self.message = "\n".join(errors)

TypeSpec = Tuple[str, Optional[Any]]

def parse_required_file(path: str) -> Dict[str, TypeSpec]:
    spec: Dict[str, TypeSpec] = {}
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            name_part, default = (line, None)
            if "=" in line:
                name_part, default = line.split("=", 1)
                default = default.strip()
            if ":" in name_part:
                name, t = (p.strip() for p in name_part.split(":", 1))
            else:
                name, t = name_part.strip(), "str"
            spec[name] = (t, default)
    return spec

def _cast(value: str, t: str):
    if t == "str":
        return value
    if t == "int":
        return int(value)
    if t == "float":
        return float(value)
    if t == "bool":
        v = value.lower()
        if v in ("1", "true", "yes", "y", "t"): return True
        if v in ("0", "false", "no", "n", "f"): return False
        raise ValueError(f"Cannot cast '{value}' to bool")
    if t == "list":
        return [i.strip() for i in value.split(",") if i.strip()]
    raise ValueError(f"Unknown type '{t}'")

class EnvSpec:
    def __init__(self, mapping: Dict[str, TypeSpec]):
        self.mapping = mapping

    @classmethod
    def from_file(cls, path: str):
        return cls(parse_required_file(path))

def validate_env(spec: EnvSpec, raise_on_error: bool = True):
    errors = []
    parsed = {}
    for name, (t, default) in spec.mapping.items():
        raw = os.getenv(name)
        if raw is None:
            if default is None:
                errors.append(f"Missing required env var: {name}")
                continue
            raw = default
        try:
            value = _cast(raw, t)
        except Exception as e:
            errors.append(f"Bad value for {name}: {e}")
            continue
        parsed[name] = value

    if errors:
        if raise_on_error:
            raise ValidationError(errors)
        return SimpleNamespace(ok=False, errors=errors, parsed=parsed)
    return SimpleNamespace(ok=True, errors=[], parsed=parsed)
