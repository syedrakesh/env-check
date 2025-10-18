# 🧩 env-check

> **Fail-fast environment validator for Python apps.**  
> Stop "missing env var" errors before your app even starts.

## 🚀 Quick Start

```bash
pip install env-check
```

### 1️⃣ Create `.env.required`
```
PORT:int=8000
DATABASE_URL
DEBUG:bool=false
```

### 2️⃣ Validate in your app
```python
from env_check import EnvSpec, validate_env

spec = EnvSpec.from_file(".env.required")
validate_env(spec)  # Raises ValidationError if something is missing
```

### 3️⃣ Use CLI
```bash
env-check check --file .env.required
```

✅ Output:
```
OK: all required env vars present
```

❌ Output:
```
ENV CHECK FAILED:
 - Missing required env var: DATABASE_URL
```

## ⚙️ Features
- `.env.required` file format with types & defaults  
- Optional type casting: `int`, `float`, `bool`, `list`  
- Clear error messages  
- CLI and Python API  
- CI/CD safe exit codes  

## 📦 Publishing
```bash
python -m build
python -m twine upload dist/*
```

## 🧾 License
MIT © 2025 Syed Rakesh Uddin
