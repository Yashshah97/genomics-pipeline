# Architecture Plan

- `genomics_pipeline/pipeline.py` — defines the pipeline architecture and stages
- `genomics_pipeline/stages.py` — contains stage definitions for DNA/RNA sequence analysis
- `genomics_pipeline/checkpointing.py` — implements checkpointing and resume functionality
- `genomics_pipeline/utils.py` — utility functions for pipeline operations, e.g., file I/O, logging
- `genomics_pipeline/tests_test_pipeline.py` — unit tests for the pipeline module
- `genomics_pipeline/core.py` — main domain logic and public entry points
