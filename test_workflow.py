import unittest

from workflow import SAMPLE, load_input, summarize


class WorkflowTests(unittest.TestCase):
    def test_synthetic_input(self):
        result = summarize(load_input(SAMPLE))
        self.assertEqual(result["bbox"], [-0.5, 0.5, 0.5, 1.5])
        self.assertEqual(result["valid_count"], 2)

    def test_reports_invalid_feature(self):
        document = {"type": "FeatureCollection", "features": [
            {"type": "Feature", "id": "bad", "geometry": {"type": "Point", "coordinates": [180, 91]}}
        ]}
        result = summarize(document)
        self.assertEqual(result["invalid"][0]["id"], "bad")
        self.assertIsNone(result["bbox"])


if __name__ == "__main__":
    unittest.main()
