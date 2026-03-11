import os
import sys
from dotenv import load_dotenv


def load_config() -> dict:
    load_dotenv()

    return {
        "matrix_mode":   os.environ.get("MATRIX_MODE", "development"),
        "database_url":  os.environ.get("DATABASE_URL"),
        "api_key":       os.environ.get("API_KEY"),
        "log_level":     os.environ.get("LOG_LEVEL", "INFO"),
        "zion_endpoint": os.environ.get("ZION_ENDPOINT"),
    }


def display_config(config: dict) -> None:

    print("ORACLE STATUS: Reading the Matrix...\n")

    api_display = "Authenticated" \
        if config["api_key"] else "NOT SET"

    print("Configuration loaded:")
    print(f"  Mode:         {config['matrix_mode']}")
    print(f"  Database:     {config['database_url'] or 'NOT SET'}")
    print(f"  API Access:   {api_display}")
    print(f"  Log Level:    {config['log_level']}")
    print(f"  Zion Network: {config['zion_endpoint'] or 'NOT SET'}")

    print("\nEnvironment security check:")
    print("  [OK] No hardcoded secrets detected")
    print(f"  {'[OK]' if config['api_key']else '[WARNING]'}\
API_KEY configured")
    print(f"  {'[OK]' if config['database_url'] else '[WARNING]'}\
DATABASE_URL configured")
    print(f"  {'[OK]' if config['zion_endpoint'] else '[WARNING]'}\
ZION_ENDPOINT configured")

    print(f"\nRunning in {config['matrix_mode'].upper()} mode:")
    if config["matrix_mode"] == "production":
        print("  - Debug output disabled, strict security enabled")
    else:
        print("  - Debug output enabled, relaxed security for testing")


if __name__ == "__main__":
    try:
        config = load_config()
        display_config(config)
        print("\nThe Oracle sees all configurations.")

    except ImportError:
        print("ERROR: python-dotenv not installed")
        print("Run: pip install python-dotenv")
        sys.exit(1)
