import unittest
from genomics_pipeline import core

class TestGenomicsPipeline(unittest.TestCase):

    def test_genomics_pipeline_run(self):
        stages = [
            lambda: {'result': 'Stage 1 completed'},
            lambda: {'checkpoint': 'Checkpoint saved', 'result': 'Stage 2 completed'}
        ]
        checkpoint_file = 'pipeline_checkpoint.txt'
        pipeline = core.GenomicsPipeline(stages, checkpoint_file)
        result = pipeline.run()
        self.assertIn('result', result)

    def test_genomics_pipeline_run_with_checkpoint(self):
        stages = [
            lambda: {'checkpoint': 'Checkpoint saved', 'result': 'Stage 1 completed'}
        ]
        checkpoint_file = 'pipeline_checkpoint.txt'
        pipeline = core.GenomicsPipeline(stages, checkpoint_file)
        with open(checkpoint_file, 'w') as f:
            f.write('Checkpoint saved')
        result = pipeline.run()
        self.assertIn('checkpoint', result)

    def test_genomics_pipeline_run_without_checkpoint(self):
        stages = [
            lambda: {'result': 'Stage 1 completed'}
        ]
        checkpoint_file = 'pipeline_checkpoint.txt'
        pipeline = core.GenomicsPipeline(stages, checkpoint_file)
        result = pipeline.run()
        self.assertIn('result', result)

if __name__ == '__main__':
    unittest.main()
