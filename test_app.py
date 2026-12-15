import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

import app
from service import requests as REQUESTS


class TestApp(unittest.TestCase):
    def setUp(self):
        REQUESTS.clear()
        self.addCleanup(REQUESTS.clear)

    def test_create_citizen_service_request(self):
        output = StringIO()
        answers = ["Alex", "Roads", "Repair a pothole", "High"]

        with patch("builtins.input", side_effect=answers):
            with redirect_stdout(output):
                app.submit_request()

        self.assertEqual(
            REQUESTS,
            [{
                "id": 1,
                "citizen": "Alex",
                "category": "Roads",
                "description": "Repair a pothole",
                "priority": "High",
                "status": "Open",
            }],
        )
        self.assertIn(
            "Request submitted successfully. ID: 1", output.getvalue()
        )

    def test_create_request_defaults_and_normalizes_priority(self):
        for priority, expected in [("", "Medium"), ("  hIgH  ", "High")]:
            with self.subTest(priority=priority):
                REQUESTS.clear()
                answers = ["Alex", "Roads", "Repair a pothole", priority]
                with patch("builtins.input", side_effect=answers):
                    with redirect_stdout(StringIO()):
                        app.submit_request()

                self.assertEqual(len(REQUESTS), 1)
                self.assertEqual(REQUESTS[0]["priority"], expected)

    def test_create_request_rejects_invalid_priority(self):
        output = StringIO()
        answers = ["Alex", "Roads", "Repair a pothole", "Urgent"]

        with patch("builtins.input", side_effect=answers):
            with redirect_stdout(output):
                app.submit_request()

        self.assertEqual(REQUESTS, [])
        self.assertIn(
            "Error: Priority must be Low, Medium, or High.", output.getvalue()
        )
        self.assertNotIn("submitted successfully", output.getvalue())

    def test_get_all_requests(self):
        app.add_request("Alex", "Roads", "Repair a pothole", "High")
        app.add_request("Sam", "Water", "Repair a leak")

        self.assertEqual(
            app.get_requests(),
            [
                {
                    "id": 1,
                    "citizen": "Alex",
                    "category": "Roads",
                    "description": "Repair a pothole",
                    "priority": "High",
                    "status": "Open",
                },
                {
                    "id": 2,
                    "citizen": "Sam",
                    "category": "Water",
                    "description": "Repair a leak",
                    "priority": "Medium",
                    "status": "Open",
                },
            ],
        )

    def test_get_all_requests_when_empty(self):
        self.assertEqual(app.get_requests(), [])

    def test_display_all_requests(self):
        app.add_request("Alex", "Roads", "Repair a pothole", "High")
        app.add_request("Sam", "Water", "Repair a leak")
        output = StringIO()

        with redirect_stdout(output):
            app.display_requests()

        self.assertEqual(
            output.getvalue(),
            "\n===== SERVICE REQUESTS =====\n"
            "\nID: 1\n"
            "Citizen: Alex\n"
            "Category: Roads\n"
            "Description: Repair a pothole\n"
            "Priority: High\n"
            "Status: Open\n"
            "\nID: 2\n"
            "Citizen: Sam\n"
            "Category: Water\n"
            "Description: Repair a leak\n"
            "Priority: Medium\n"
            "Status: Open\n",
        )

    def test_display_requests_when_empty(self):
        output = StringIO()

        with redirect_stdout(output):
            app.display_requests()

        self.assertEqual(output.getvalue(), "\nNo requests available.\n")

if __name__ == "__main__":
    unittest.main()
