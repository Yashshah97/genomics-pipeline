import unittest
from tempfile import TemporaryDirectory
from genomics_pipeline import utils

class TestUtils(unittest.TestCase):

    def test_create_temp_file(self):
        with TemporaryDirectory() as tmpdir:
            file_path = utils.create_temp_file(suffix='.txt', directory=tmpdir)
            self.assertTrue(os.path.exists(file_path))
            os.remove(file_path)

    def test_get_temp_dir(self):
        temp_dir = utils.get_temp_dir()
        self.assertIsInstance(temp_dir, str)

    def test_ensure_dir(self):
        with TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, 'test')
            utils.ensure_dir(path)
            self.assertTrue(os.path.exists(path))

    def test_get_file_size(self):
        with TemporaryDirectory() as tmpdir:
            file_path = utils.create_temp_file(suffix='.txt', directory=tmpdir)
            size_before = utils.get_file_size(file_path)
            os.truncate(file_path, 0)
            size_after = utils.get_file_size(file_path)
            self.assertEqual(size_before, size_after)

if __name__ == '__main__':
    unittest.main()
