import unittest
from genomics_pipeline import pipeline

class TestPipeline(unittest.TestCase):
    def test_stage_run(self):
        class MockStage(pipeline.Stage):
            def run(self, data):
                return "Mock result"

        stage = MockStage()
        self.assertEqual(stage.run(None), "Mock result")

    def test_pipeline_add_stage(self):
        pipeline_instance = pipeline.Pipeline()
        stage = pipeline.Stage()
        pipeline_instance.add_stage(stage)
        self.assertIn(stage, pipeline_instance.stages)

    def test_pipeline_run_stage(self):
        class MockStage(pipeline.Stage):
            def run(self, data):
                return "Mock result"

        stage = MockStage()
        pipeline_instance = pipeline.Pipeline([stage])
        output_data = pipeline_instance.run_stage(stage, None)
        self.assertEqual(output_data, "Mock result")

    def test_pipeline_run_pipeline(self):
        class ReadSequence(pipeline.Stage):
            def run(self, data):
                return "ATCG"

        class FilterSequences(pipeline.Stage):
            def run(self, data):
                return "Filtered ATCG"

        pipeline_instance = pipeline.Pipeline([ReadSequence(), FilterSequences()])
        output_data = pipeline_instance.run_pipeline(None)
        self.assertEqual(output_data, "Filtered ATCG")

if __name__ == "__main__":
    unittest.main()
