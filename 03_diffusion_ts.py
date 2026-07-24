#!/usr/bin/env python3
"""Clone, install, and smoke-test the official Diffusion-TS repo."""

from pathlib import Path
import argparse
import shutil
import subprocess


ROOT = Path(__file__).resolve().parent
REPO = ROOT / "repos" / "diffusion_ts"
VENV = ROOT / ".venv-diffusion-ts-py310"
REPO_URL = "https://github.com/Y-debug-sys/Diffusion-TS.git"
DATASETS = ["ETTh1", "ETTh2", "Energy", "Stocks"]


def run(command, cwd=None):
    print("$", " ".join(map(str, command)))
    subprocess.run(command, cwd=cwd, check=True)


def clone():
    REPO.parent.mkdir(parents=True, exist_ok=True)
    if not (REPO / ".git").exists():
        run(["git", "clone", REPO_URL, str(REPO)])
    else:
        run(["git", "pull", "--ff-only"], cwd=REPO)


def install():
    requirements = REPO / "requirements.txt"
    if not requirements.exists():
        raise FileNotFoundError(requirements)
    if shutil.which("uv") is None:
        raise RuntimeError(
            "uv is not installed. Install it first, restart the shell, then rerun: "
            "curl -LsSf https://astral.sh/uv/install.sh | sh"
        )

    # scikit-learn==1.1.2 has a Python 3.10 wheel but fails to build on 3.11.
    run(["uv", "venv", "--python", "3.10", str(VENV)])
    python = VENV / "bin" / "python"
    run(["uv", "pip", "install", "--python", str(python), "-r", str(requirements)])


def smoke():
    python = VENV / "bin" / "python"
    if not python.exists():
        raise RuntimeError("Run --install first")
    run([str(python), "main.py", "--help"], cwd=REPO)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--clone", action="store_true")
    parser.add_argument("--install", action="store_true")
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()

    clone()
    print("datasets:", ", ".join(DATASETS))
    if args.install:
        install()
    if args.smoke:
        smoke()


if __name__ == "__main__":
    main()
