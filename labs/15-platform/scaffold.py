"""Yeni ML projesi iskeletini bir dizine yazar."""

from pathlib import Path


def scaffold(target: Path, name: str) -> None:
    target.mkdir(parents=True, exist_ok=True)
    (target / "README.md").write_text(f"# {name}\n\nMLflow experiment: {name}\n", encoding="utf-8")
    (target / "pyproject.toml").write_text(
        f'[project]\nname = "{name}"\nversion = "0.1.0"\nrequires-python = ">=3.11"\n',
        encoding="utf-8",
    )
