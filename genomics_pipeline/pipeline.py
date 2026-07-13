"""
Genomics Batch Pipeline Module
================================

This module defines the pipeline architecture and stages for DNA/RNA sequence analysis.

Classes:
    Pipeline: Represents a multi-stage pipeline with checkpointing and resume support.
"""

class Stage:
    """Base class for pipeline stages."""
    def run(self, data):
        raise NotImplementedError("Subclasses must implement `run` method")


class Pipeline:
    """Multi-stage pipeline with checkpointing and resume support."""
    def __init__(self, stages=None):
        self.stages = stages or []
        self.checkpoint = {}

    def add_stage(self, stage):
        """Add a new stage to the pipeline."""
        self.stages.append(stage)

    def run_stage(self, stage, data, checkpoint=False):
        """Run a single stage with optional checkpointing."""
        if checkpoint:
            self.checkpoint[stage.__class__.__name__] = data
        return stage.run(data)

    def run_pipeline(self, data, resume=False):
        """
        Run the pipeline from start to finish.

        Args:
            data: Initial input data.
            resume (bool): Resume running from last checkpoint. Defaults to False.

        Returns:
            Final output data after all stages have completed.
        """
        if resume and self.checkpoint:
            for stage_name, data in self.checkpoint.items():
                for stage in self.stages:
                    if stage.__class__.__name__ == stage_name:
                        data = stage.run(data)
                        break
        else:
            for stage in self.stages:
                data = stage.run(data)
        return data

# Example usage:
if __name__ == "__main__":
    class ReadSequence(Stage):
        def run(self, data):
            # Simulate reading a DNA/RNA sequence from file
            print("Reading sequence...")
            return "ATCG"

    class FilterSequences(Stage):
        def run(self, data):
            # Simulate filtering out low-quality sequences
            print("Filtering sequences...")
            return "Filtered ATCG"

    pipeline = Pipeline([ReadSequence(), FilterSequences()])
    output_data = pipeline.run_pipeline(None)
    print(output_data)  # Output: Filtered ATCG
