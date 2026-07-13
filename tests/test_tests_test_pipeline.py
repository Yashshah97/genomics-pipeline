import unittest
from tempfile import TemporaryDirectory
from genomics_pipeline import tests_test_pipeline

class TestTestsTestPipeline(unittest.TestCase):
    def test_temp_dir_cleanup(self) -> None:
        with TemporaryDirectory() as temp_dir:
            self.tests_test_pipeline = tests_test_pipeline.TestPipeline(temp_dir)
            self.assertTrue(temp_dir in self.tests_test_pipeline.temp_dir.name)

if __name__ == "__main__":
    unittest.main()
