import unittest
from pathlib import Path
from app import load_catalog, recommend


class ProjectTests(unittest.TestCase):
    def test_related_title_first_and_excludes_query(self):
        catalog = load_catalog(Path("data/movies.csv"))
        results = recommend(catalog, "orbit rescue", 3)
        self.assertEqual(results[0]["title"], "Station Echo")
        self.assertEqual(results[0]["shared_genres"], ["adventure", "sci-fi"])
        self.assertNotIn("Orbit Rescue", [row["title"] for row in results])
        self.assertLessEqual(len(results), 3)

    def test_unknown_title(self):
        with self.assertRaisesRegex(ValueError, "Unknown title"):
            recommend(load_catalog(Path("data/movies.csv")), "Missing")


if __name__ == "__main__":
    unittest.main()
