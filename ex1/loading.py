import importlib
import sys
from typing import Any

PACKAGE_DESCRIPTIONS = {
    "pandas":     "Data manipulation ready",
    "numpy":      "Numerical computation ready",
    "requests":   "Network access ready",
    "matplotlib": "Visualization ready",
}


def check_package(package_name: str) -> bool:
    try:
        module = importlib.import_module(package_name)

        version = module.__version__
        desc = PACKAGE_DESCRIPTIONS.get(package_name, "ready")

        print(f"[OK] {package_name} ({version}) - {desc}")
        return True

    except ImportError:
        print(f"[MISSING] {package_name} - not installed")
        return False


def check_all_dependencies() -> bool:
    print("Checking dependencies:")

    packages = ["pandas", "numpy", "requests", "matplotlib"]

    results = []
    for pack in packages:
        ok = check_package(pack)
        results.append(ok)

    return all(results)


def generate_matrix_data() -> Any:
    import numpy as np
    import pandas as pd
    print("\nAnalyzing Matrix data...")

    np.random.seed(42)
    data_points = 1000

    data = {
        "agent_id": range(data_points),
        "response_time": np.random.normal(loc=50, scale=15, size=data_points),
        "threat_level": np.random.randint(1, 10, size=data_points),
        "sector": np.random.choice(["Alpha", "Beta", "Gamma"],
                                   size=data_points),
    }

    df = pd.DataFrame(data)
    print(f"Processing {data_points} data points...")
    print(f"Average response time: {df['response_time'].mean():.2f}ms")
    print(f"Max threat level: {df['threat_level'].max()}")

    return df


def generate_visualization(df: Any) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    print("Generating visualization...")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    ax1.hist(df["response_time"], bins=30, color="green", alpha=0.7)
    ax1.set_title("Agent Response Times")
    ax1.set_xlabel("Response Time (ms)")
    ax1.set_ylabel("Frequency")

    sector_threat = df.groupby("sector")["threat_level"].mean()
    ax2.bar(sector_threat.index, sector_threat.values,
            color="red", alpha=0.7)
    ax2.set_title("Average Threat Level by Sector")
    ax2.set_xlabel("Sector")
    ax2.set_ylabel("Threat Level")

    plt.tight_layout()
    plt.savefig("matrix_analysis.png")
    plt.close()

    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def show_dependency_management_comparison() -> None:
    print("\n--- Dependency Management Comparison ---")

    print("\nPIP approach:")
    print("  File: requirements.txt")
    print("  Install: pip install -r requirements.txt")
    print("  Pros: simple, built into Python")
    print("  Cons: no automatic lock file, manual venv management")

    print("\nPoetry approach:")
    print("  File: pyproject.toml")
    print("  Install: poetry install")
    print("  Run: poetry run python loading.py")
    print("  Pros: automatic venv, lock file, conflict detection")
    print("  Cons: must install Poetry separately")


if __name__ == "__main__":
    print("LOADING STATUS: Loading programs...\n")

    all_ok = check_all_dependencies()

    if not all_ok:
        print("\nMissing dependencies detected!")
        print("To install with pip:")
        print("  pip install -r requirements.txt")
        print("\nTo install with Poetry:")
        print("  poetry install")
        sys.exit(1)

    df = generate_matrix_data()

    generate_visualization(df)

    show_dependency_management_comparison()
