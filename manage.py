#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import subprocess
import sys
from pathlib import Path


def _ensure_venv():
    """If run with global Python without Django, delegate to project .venv."""
    if sys.prefix != sys.base_prefix:
        return
    try:
        import django  # noqa: F401
        return
    except ImportError:
        pass

    base_dir = Path(__file__).resolve().parent
    venv_python = (
        base_dir / ".venv" / "Scripts" / "python.exe"
        if os.name == "nt"
        else base_dir / ".venv" / "bin" / "python"
    )
    if venv_python.exists():
        raise SystemExit(subprocess.call([str(venv_python), *sys.argv]))


def main():
    """Run administrative tasks."""
    _ensure_venv()
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "glovus_project.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
