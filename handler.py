import json
import urllib.request
import urllib.error

# Your exact Zoho Access Token is hardcoded right here
ZOHO_ACCESS_TOKEN = "YOUR_ZOHO_ACCESS_TOKEN_HERE"

# The CORRECT Indian API domain specifically for Zoho Recruit
BASE_URL = "https://recruit.zoho.in/recruit/v2"


def get_headers():
    return {
        "Authorization": f"Zoho-oauthtoken {ZOHO_ACCESS_TOKEN}",
        "Content-Type": "application/json",
    }


def build_response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }


def get_jobs(event, context):
    """GET /jobs - Unified API format for Open Jobs"""
    try:
        req = urllib.request.Request(f"{BASE_URL}/Job_Openings", headers=get_headers())
        with urllib.request.urlopen(req) as response:
            raw_data = response.read().decode("utf-8")

            # Safety net for empty responses (when you have 0 jobs)
            if not raw_data.strip():
                return build_response(200, [])

            data = json.loads(raw_data)
            zoho_jobs = data.get("data", [])

            unified_jobs = []
            for job in zoho_jobs:
                status = "OPEN" if job.get("Job_Status") == "In-progress" else "CLOSED"
                unified_jobs.append(
                    {
                        "id": job.get("id"),
                        "title": job.get("Job_Title"),
                        "location": job.get("City", "Remote"),
                        "status": status,
                        "external_url": f"https://recruit.zoho.in/jobs/{job.get('id')}",
                    }
                )
            return build_response(200, unified_jobs)

    except urllib.error.HTTPError as e:
        return build_response(
            e.code, {"error": "Zoho API Error", "details": e.read().decode("utf-8")}
        )
    except Exception as e:
        return build_response(
            500, {"error": "Internal Server Error", "details": str(e)}
        )


def create_candidate(event, context):
    """POST /candidates - Standardized Candidate Payload"""
    try:
        body = json.loads(event.get("body", "{}"))
        job_id = body.get("job_id")

        if not job_id:
            return build_response(400, {"error": "job_id is required"})

        zoho_payload = {
            "data": [
                {
                    "First_Name": body.get("name", "Candidate").split()[0],
                    "Last_Name": "Applicant",
                    "Email": body.get("email"),
                    "Phone": body.get("phone"),
                }
            ]
        }
        req = urllib.request.Request(
            f"{BASE_URL}/Candidates",
            data=json.dumps(zoho_payload).encode("utf-8"),
            headers=get_headers(),
            method="POST",
        )

        with urllib.request.urlopen(req) as response:
            raw_data = response.read().decode("utf-8")
            data = json.loads(raw_data) if raw_data.strip() else {}
            return build_response(
                201,
                {
                    "message": "Candidate created",
                    "candidate_id": data.get("data", [{}])[0]
                    .get("details", {})
                    .get("id"),
                    "job_id": job_id,
                },
            )

    except urllib.error.HTTPError as e:
        return build_response(
            e.code, {"error": "Zoho API Error", "details": e.read().decode("utf-8")}
        )
    except Exception as e:
        return build_response(
            500, {"error": "Internal Server Error", "details": str(e)}
        )


def get_applications(event, context):
    """GET /applications?job_id=... - Unified Application List"""
    query_params = event.get("queryStringParameters") or {}
    job_id = query_params.get("job_id")

    if not job_id:
        return build_response(400, {"error": "Missing job_id"})

    try:
        req = urllib.request.Request(
            f"{BASE_URL}/Job_Openings/{job_id}/Associated_Candidates",
            headers=get_headers(),
        )
        with urllib.request.urlopen(req) as response:
            raw_data = response.read().decode("utf-8")
            if not raw_data.strip():
                return build_response(200, [])

            data = json.loads(raw_data)
            unified_apps = [
                {
                    "id": app.get("id"),
                    "candidate_name": app.get("First_Name", ""),
                    "email": app.get("Email"),
                    "status": "APPLIED",
                }
                for app in data.get("data", [])
            ]
            return build_response(200, unified_apps)

    except urllib.error.HTTPError as e:
        return build_response(
            e.code, {"error": "Zoho API Error", "details": e.read().decode("utf-8")}
        )
    except Exception as e:
        return build_response(
            500, {"error": "Internal Server Error", "details": str(e)}
        )
