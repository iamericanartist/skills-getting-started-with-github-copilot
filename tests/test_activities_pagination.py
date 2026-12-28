import unittest

from fastapi.testclient import TestClient

import src.app as app_module


class ActivitiesPaginationTests(unittest.TestCase):
    def setUp(self):
        self.original_activities = app_module.activities
        self.activities = {
            f"Activity {number}": {
                "description": f"Description {number}",
                "schedule": f"Schedule {number}",
                "max_participants": 10,
                "participants": [],
            }
            for number in range(1, 4)
        }
        app_module.activities = self.activities
        self.client = TestClient(app_module.app)

    def tearDown(self):
        app_module.activities = self.original_activities

    def test_omitted_pagination_keeps_legacy_response(self):
        response = self.client.get("/activities")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), self.activities)
        self.assertNotIn("activities", response.json())

    def test_page_and_page_size_return_slice_and_metadata(self):
        response = self.client.get("/activities?page=2&page_size=2")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {
                "activities": {"Activity 3": self.activities["Activity 3"]},
                "page": 2,
                "page_size": 2,
                "total": 3,
                "pages": 2,
            },
        )

    def test_page_size_without_page_defaults_to_first_page(self):
        response = self.client.get("/activities?page_size=2")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["page"], 1)
        self.assertEqual(
            list(response.json()["activities"]),
            ["Activity 1", "Activity 2"],
        )

    def test_invalid_pagination_parameters_return_422(self):
        for params in (
            {"page": "0"},
            {"page": "not-a-number"},
            {"page_size": "0"},
            {"page_size": "101"},
            {"page_size": "not-a-number"},
        ):
            with self.subTest(params=params):
                response = self.client.get("/activities", params=params)
                self.assertEqual(response.status_code, 422)

    def test_out_of_range_page_returns_empty_activities(self):
        response = self.client.get("/activities?page=4&page_size=1")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["activities"], {})
        self.assertEqual(response.json()["total"], 3)
        self.assertEqual(response.json()["pages"], 3)

    def test_empty_collection_returns_zero_metadata(self):
        app_module.activities = {}

        response = self.client.get("/activities?page=1")

        self.assertEqual(
            response.json(),
            {
                "activities": {},
                "page": 1,
                "page_size": 10,
                "total": 0,
                "pages": 0,
            },
        )


if __name__ == "__main__":
    unittest.main()
