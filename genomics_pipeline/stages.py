"""
Module containing stage definitions for DNA/RNA sequence analysis.

Each stage is a callable function that takes a single argument `data` and returns the processed data.
"""

from typing import Any

class Stage:
    """Base class for stages."""
    def __init__(self, name: str):
        self.name = name

    def process(self, data: Any) -> Any:
        raise NotImplementedError("Subclasses must implement this method.")

class TrimStage(Stage):
    """
    Trims adapter sequences from the input DNA/RNA sequence.

    Args:
        data (str): Input DNA/RNA sequence.
    """
    def __init__(self):
        super().__init__("Trim")

    def process(self, data: str) -> str:
        # Simple implementation for demonstration purposes
        return data.replace("adapter_sequence", "")

class FilterStage(Stage):
    """
    Filters out low-quality bases from the input DNA/RNA sequence.

    Args:
        data (str): Input DNA/RNA sequence.
    """
    def __init__(self, quality_threshold: int = 20):
        super().__init__("Filter")
        self.quality_threshold = quality_threshold

    def process(self, data: str) -> str:
        # Simple implementation for demonstration purposes
        return "".join([base for base in data if ord(base) >= self.quality_threshold])

class MapStage(Stage):
    """
    Maps input DNA/RNA sequence to a specific reference genome.

    Args:
        data (str): Input DNA/RNA sequence.
    """
    def __init__(self, reference_genome: str):
        super().__init__("Map")
        self.reference_genome = reference_genome

    def process(self, data: str) -> str:
        # Simple implementation for demonstration purposes
        return f"{data} mapped to {self.reference_genome}"
