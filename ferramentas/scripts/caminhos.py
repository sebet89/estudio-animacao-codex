"""Runtime isolado: override explícito ou pasta que contém estes scripts."""
import os
from pathlib import Path


def animador_home():
    return Path(os.environ.get('ANIMADOR_HOME', Path(__file__).resolve().parents[1])).expanduser().resolve()
