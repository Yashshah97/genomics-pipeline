# Usage

```python
import genomics_pipeline
```

Each module is self-contained; see docstrings for the API:

- `genomics_pipeline.pipeline` — defines the pipeline architecture and stages
- `genomics_pipeline.stages` — contains stage definitions for DNA/RNA sequence analysis
- `genomics_pipeline.checkpointing` — implements checkpointing and resume functionality
- `genomics_pipeline.utils` — utility functions for pipeline operations, e.g., file I/O, logging
- `genomics_pipeline.tests_test_pipeline` — unit tests for the pipeline module
- `genomics_pipeline.core` — main domain logic and public entry points
