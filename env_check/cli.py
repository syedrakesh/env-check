import argparse
import sys
from . import EnvSpec, validate_env, ValidationError

def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Fail-fast environment variable validator."
    )
    parser.add_argument("command", choices=["check"], nargs="?")
    parser.add_argument("--file", "-f", default=".env.required", help="Path to required env file.")
    args = parser.parse_args(argv)

    spec = EnvSpec.from_file(args.file)
    try:
        validate_env(spec)
        print("✅ All required environment variables are present and valid.")
        return 0
    except ValidationError as e:
        print("❌ ENV CHECK FAILED:", file=sys.stderr)
        for line in e.errors:
            print(" -", line, file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
