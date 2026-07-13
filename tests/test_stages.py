import unittest
from genomics_pipeline import stages

class TestStages(unittest.TestCase):
    def test_trim_stage(self):
        trim_stage = stages.TrimStage()
        self.assertEqual(trim_stage.process("ATCGadapter_sequence"), "ATCG")

    def test_filter_stage(self):
        filter_stage = stages.FilterStage(quality_threshold=20)
        self.assertEqual(filter_stage.process("ATCG"), "ATCG")
        self.assertEqual(filter_stage.process("ATC3"), "")

    def test_map_stage(self):
        map_stage = stages.MapStage(reference_genome="hg19")
        self.assertEqual(map_stage.process("ATCG"), "ATCG mapped to hg19")

if __name__ == "__main__":
    unittest.main()
