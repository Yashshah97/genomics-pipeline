"""
Checkpointing module for the genomics pipeline.

This module provides a simple way to save and load the state of the pipeline,
enabling resume functionality in case of failures or interruptions.
"""

import json
import os
from tempfile import NamedTemporaryFile

class Checkpointer:
    def __init__(self, checkpoint_dir):
        self.checkpoint_dir = checkpoint_dir

    def save(self, stage_name, data):
        """
        Save the pipeline state to a temporary file.

        :param str stage_name: The name of the current stage.
        :param dict data: The data to be saved.
        """
        with NamedTemporaryFile(dir=self.checkpoint_dir, delete=False) as f:
            json.dump({'stage': stage_name, 'data': data}, f)
            return os.path.abspath(f.name)

    def load(self, checkpoint_file):
        """
        Load the pipeline state from a temporary file.

        :param str checkpoint_file: The path to the checkpoint file.
        :return: A dictionary containing the loaded data.
        """
        with open(checkpoint_file, 'r') as f:
            return json.load(f)['data']

def get_checkpoint_dir():
    """
    Get the directory where checkpoints will be stored.

    :return: The path to the checkpoint directory.
    """
    return os.path.join(os.getcwd(), '.genomics_pipeline_checkpoints')

def create_checkpoint_dir():
    """
    Create the checkpoint directory if it doesn't exist.
    """
    dir_path = get_checkpoint_dir()
    os.makedirs(dir_path, exist_ok=True)
