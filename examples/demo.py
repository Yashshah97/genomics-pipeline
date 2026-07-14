"""Demo for Genomics Batch Pipeline."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import genomics_pipeline

print("Genomics Batch Pipeline", "v" + genomics_pipeline.__version__)
print("modules:", [m for m in dir(genomics_pipeline) if not m.startswith('_')])
