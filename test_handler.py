import json
import unittest
from unittest.mock import patch, MagicMock
import handler  # Imports your handler.py file


class TestATSIntegration(unittest.TestCase):

    @patch("handler.urllib.request.urlopen")
    def test_get_jobs_success(self, mock_urlopen):
        # 1. Setup the fake Zoho API response
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps(
            {
                "data": [
                    {
                        "id": "ZR_123",
                        "Job_Title": "Cloud DevOps Engineer",
                        "City": "Remote",
                        "Job_Status": "In-progress",
                    }
                ]
            }
        ).encode("utf-8")
        mock_response.__enter__.return_value = mock_response
        mock_urlopen.return_value = mock_response

        # 2. Run your function
        response = handler.get_jobs({}, None)
        body = json.loads(response["body"])

        # 3. Assert your logic worked
        self.assertEqual(response["statusCode"], 200)
        self.assertEqual(len(body), 1)
        self.assertEqual(body[0]["title"], "Cloud DevOps Engineer")
        self.assertEqual(body[0]["status"], "OPEN")

    @patch("handler.urllib.request.urlopen")
    def test_create_candidate_missing_job_id(self, mock_urlopen):
        # 1. Setup a request with missing job_id
        event = {
            "body": json.dumps(
                {"name": "Suryaprakash Bandoju", "email": "surya@example.com"}
            )
        }

        # 2. Run the function
        response = handler.create_candidate(event, None)

        # 3. Assert it catches the error
        self.assertEqual(response["statusCode"], 400)
        self.assertIn("job_id is required", response["body"])

    @patch("handler.urllib.request.urlopen")
    def test_get_applications_success(self, mock_urlopen):
        # 1. Setup the fake Zoho API response
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps(
            {
                "data": [
                    {
                        "id": "APP_456",
                        "First_Name": "Surya",
                        "Last_Name": "Bandoju",
                        "Email": "surya@example.com",
                    }
                ]
            }
        ).encode("utf-8")
        mock_response.__enter__.return_value = mock_response
        mock_urlopen.return_value = mock_response

        # 2. Run your function
        event = {"queryStringParameters": {"job_id": "ZR_123"}}
        response = handler.get_applications(event, None)
        body = json.loads(response["body"])

        # 3. Assert your logic worked
        self.assertEqual(response["statusCode"], 200)
        self.assertEqual(body[0]["candidate_name"], "Surya Bandoju")
        self.assertEqual(body[0]["email"], "surya@example.com")


if __name__ == "__main__":
    unittest.main()
