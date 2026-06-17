#!/usr/bin/env python3
"""Create a PEP 668-safe Forge development virtual environment."""

from __future__ import annotations

import argparse
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_VENV = ROOT / ".venv"
PY_VERSION = f"python{sys.version_info.major}.{sys.version_info.minor}"
PTH_FILE_NAME = "forge-control-plane.pth"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Set up a source-linked Forge venv without writing to system Python.")
    parser.add_argument("--venv", type=Path, default=DEFAULT_VENV, help="Virtualenv path. Default: .venv")
    parser.add_argument("--dry-run", action="store_true", help="Print actions without creating files")
    return parser.parse_args()


def site_packages_dir(venv_path: Path) -> Path:
    return venv_path / "lib" / PY_VERSION / "site-packages"


def main() -> int:
    args = parse_args()
    venv_path = args.venv.resolve() if args.venv.is_absolute() else (ROOT / args.venv).resolve()
    python_bin = venv_path / "bin" / "python"
    site_packages = site_packages_dir(venv_path)
    pth_path = site_packages / PTH_FILE_NAME

    print(f"Create source-linked venv: {venv_path}")
    print("- with_pip=False avoids Debian/Ubuntu PEP 668 system-pip writes")
    print("- system_site_packages=True reuses already installed local dependencies")
    print(f"- {PTH_FILE_NAME} points Python at this Forge checkout")

    if args.dry_run:
        print(f"$ create venv at {venv_path} with with_pip=False system_site_packages=True")
        print(f"$ write {pth_path} -> {ROOT}")
    else:
        venv.EnvBuilder(with_pip=False, system_site_packages=True, symlinks=True).create(venv_path)
        site_packages.mkdir(parents=True, exist_ok=True)
        pth_path.write_text(f"{ROOT}\n", encoding="utf-8")

    print()
    print("Forge is available through this interpreter:")
    print(f"  {python_bin} -m forge --help")
    print()
    print("Use it from an external project like this:")
    print("  cd /home/cgs/github_projects/my-new-project")
    print(f"  {python_bin} -m forge run software-rd --here")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
