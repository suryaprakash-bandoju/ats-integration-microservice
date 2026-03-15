import json

def build_response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body)
    }

def get_jobs(event, context):
    """GET /jobs - Mocked Response for Local Testing"""
    # 1. This is the fake data Breezy WOULD have sent us
    mock_breezy_response = [
        {
            "_id": "mock_job_123",
            "name": "Cloud DevOps Engineer",
            "location": {"name": "Remote"},
            "state": "published",
            "url": "https://breezy.hr/mock-job-1"
        },
        {
            "_id": "mock_job_456",
            "name": "Backend Python Developer",
            "location": {"name": "Hyderabad"},
            "state": "closed",
            "url": "https://breezy.hr/mock-job-2"
        }
    ]
    
    # 2. This is your code successfully mapping it to the required unified format
    unified_jobs = []
    for job in mock_breezy_response:
        status_map = {"published": "OPEN", "closed": "CLOSED", "draft": "DRAFT"}
        current_state = job.get("state", "draft")
        
        unified_jobs.append({
            "id": job.get("_id"),
            "title": job.get("name"),
            "location": job.get("location", {}).get("name", "Remote"),
            "status": status_map.get(current_state, "DRAFT"),
            "external_url": job.get("url")
        })
    
    return build_response(200, unified_jobs)

def create_candidate(event, context):
    """POST /candidates - Mocked Response"""
    body = json.loads(event.get("body", "{}"))
    job_id = body.get("job_id")
    
    if not job_id:
        return build_response(400, {"error": "job_id is required"})
        
    # Fake successful creation response
    return build_response(201, {
        "message": "Candidate created successfully (Mocked)", 
        "candidate_id": "mock_candidate_789",
        "job_id": job_id
    })

def get_applications(event, context):
    """GET /applications?job_id=... - Mocked Response"""
    query_params = event.get("queryStringParameters") or {}
    job_id = query_params.get("job_id")
    
    if not job_id:
        return build_response(400, {"error": "Missing required query parameter: job_id"})
        
    # Fake application data returning from Breezy
    mock_applications = [
        {
            "_id": "mock_app_001",
            "name": "Jane Doe",
            "email_address": "jane.doe@example.com",
            "status": "APPLIED"
        }
    ]
    
    unified_apps = []
    for app in mock_applications:
        unified_apps.append({
            "id": app.get("_id"),
            "candidate_name": app.get("name"),
            "email": app.get("email_address"),
            "status": app.get("status") 
        })
    
    return build_response(200, unified_apps)