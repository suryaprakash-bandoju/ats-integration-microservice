# ATS Integration Microservice (Zoho Recruit)

A serverless Python microservice providing a unified REST API for integrating with Applicant Tracking Systems. Built with AWS Lambda, the Serverless Framework, and fully tested using `pytest`.

**Note on ATS Selection:** This service integrates with **Zoho Recruit** to map standard candidate and job data to their specific `Job_Openings` and `Candidates` modules via their REST API.

---

## 1. Project Structure
* `serverless.yml`: Infrastructure-as-code defining the AWS Lambda functions and API Gateway endpoints.
* `handler.py`: The core Python logic that handles routing, error handling, and payload mapping to Zoho Recruit's API format.
* `test_handler.py`: A comprehensive unit test suite using `unittest.mock` to validate data formatting without requiring live API calls.

## 2. How to Run the Unit Tests (Recommended)
This project includes automated tests to prove the data mapping and error handling logic works flawlessly.

1. Install pytest:
   ```cmd
   pip install pytest