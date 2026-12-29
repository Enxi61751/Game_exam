"""Assemble one isolated Harbor 0.23.0 checkout using only local Git history."""
import argparse
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile

HERE = Path(__file__).resolve().parent
BASE = "7998e10f62811de00a0145ab90480a254a3fc827"
PROJECTS = ("Cards-NMMO", "AgenticSTS", "LOLPlay", "Vending-Bench", "PuzzleJAX")


def prepare(project: str, destination: Path) -> None:
    destination = destination.resolve()
    if destination.exists() or destination.is_relative_to(HERE.parent):
        raise ValueError("Choose a new directory outside this checkout")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        work = Path(tmp) / "Game_exam"
        archive = Path(tmp) / "base.tar"
        subprocess.run(
            ["git", "-c", "core.autocrlf=false", "archive", "--format=tar",
             "--output", str(archive), BASE],
            cwd=HERE.parent, check=True,
        )
        with tarfile.open(archive) as source:
            source.extractall(work, filter="data")
        overlay = HERE / project
        for path in sorted(overlay.rglob("*")):
            rel = path.relative_to(overlay)
            if "__pycache__" in rel.parts or path.suffix == ".pyc":
                continue
            if path.is_symlink():
                raise ValueError(f"Unexpected symlink in project: {rel}")
            if path.is_file():
                out = work / rel
                out.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, out)
                if path.suffix == ".sh":
                    out.chmod(0o755)
        work.rename(destination)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", choices=PROJECTS)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    prepare(args.project, args.destination)
    print(args.destination.resolve())
