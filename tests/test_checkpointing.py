import unittest
from tempfile import TemporaryDirectory
from genomics_pipeline import checkpointing

class TestCheckpointing(unittest.TestCase):
    def test_get_checkpoint_dir(self):
        self.assertIsInstance(checkpointing.get_checkpoint_dir(), str)

    def test_create_checkpoint_dir(self):
        with TemporaryDirectory() as tmpdir:
            os.chdir(tmpdir)
            checkpointing.create_checkpoint_dir()
            self.assertTrue(os.path.exists(checkpointing.get_checkpoint_dir()))

    def test_Checkpointer_init(self):
        checkpointer = checkpointing.Checkpointer('/tmp/checkpoints')
        self.assertEqual(checkpointer.checkpoint_dir, '/tmp/checkpoints')

    def test_Checkpointer_save(self):
        with TemporaryDirectory() as tmpdir:
            os.chdir(tmpdir)
            checkpointer = checkpointing.Checkpointer('.genomics_pipeline_checkpoints')
            checkpoint_file = checkpointer.save('stage1', {'key': 'value'})
            self.assertTrue(os.path.exists(checkpoint_file))

    def test_Checkpointer_load(self):
        with TemporaryDirectory() as tmpdir:
            os.chdir(tmpdir)
            checkpointer = checkpointing.Checkpointer('.genomics_pipeline_checkpoints')
            data = checkpointer.save('stage1', {'key': 'value'})
            loaded_data = checkpointer.load(data)
            self.assertEqual(loaded_data, {'key': 'value'})

if __name__ == '__main__':
    unittest.main()
