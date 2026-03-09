import os
import shutil
from pathlib import Path

def main():
    project_root = Path(__file__).parent.parent
    
    print("==========================================")
    print("   Resetting Project State (v1.4.0)")
    print("==========================================")
    
    # 1. Clear __pycache__
    print("🧹 Clearing Python caches...")
    for p in project_root.rglob("__pycache__"):
        shutil.rmtree(p)
        print(f"   - Removed {p.relative_to(project_root)}")

    # 2. Clear build artifacts
    print("🧹 Clearing build artifacts...")
    dist_dirs = ["frontend/dist", "backend/.mypy_cache", "backend/.pytest_cache"]
    for d in dist_dirs:
        path = project_root / d
        if path.exists():
            shutil.rmtree(path)
            print(f"   - Removed {d}")

    # 3. Instruction for containers
    print("\n✅ Local filesystem cleaned.")
    print("ℹ️  Note: The Makefile also runs 'docker compose down --volumes' to clear database/storage state.")
    print("==========================================")

if __name__ == "__main__":
    main()
