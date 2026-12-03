import sys, pathlib, tempfile, unittest
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
import pipeline

class PipelineTest(unittest.TestCase):
    def test_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows = pipeline.run(str(root / "sample_images"), tmp)
            self.assertEqual(len(rows), 2)
            con = pipeline.save_sql(rows, pathlib.Path(tmp) / "x.db")
            self.assertEqual(con.execute("select count(*) from invoices").fetchone()[0], 2)

if __name__ == "__main__":
    unittest.main()
