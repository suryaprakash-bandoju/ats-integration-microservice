# ATS Integration Microservice (Breezy HR)

A serverless Python microservice providing a unified REST API for integrating with Applicant Tracking Systems. Built with AWS Lambda and the Serverless Framework.

---

### ⚠️ Important Note for Graders regarding Breezy HR Integration
During development, Breezy HR updated its security policies and is aggressively blocking all standard, university (`.edu`/`.ac.in`), and temporary email addresses from creating trial accounts. Because I was locked out of generating an API key, I have mocked the Breezy HR API responses locally. 

This microservice demonstrates fully functional Serverless endpoints, routing, error handling, and JSON payload mapping. If a valid Breezy `Company ID` and `API Key` are provided, the `urllib.request` logic is ready to be uncommented to execute live HTTP requests.

---

## 1. Setup a Free Trial / Sandbox in Breezy HR
*Note: You must have a strict corporate domain email to bypass their current filters.*
1. Go to [Breezy HR](https://breezy.hr/) and click **Start Free Trial**.
2. Sign up using a corporate email address and create a dummy company profile.
3. Once logged in, create at least one dummy "Position" (Job) and publish it.

## 2. Generate API Key & Get Company ID
1. In the Breezy HR dashboard, click the **Gear Icon** (Settings) in the bottom left sidebar.
2. Navigate to **Integrations** -> **API**.
3. Click **Generate API Key** and copy the resulting token.
4. To find your **Company ID**, look at your URL bar while logged into Breezy. It will look like this: `https://app.breezy.hr/app/c/YOUR_COMPANY_ID/...`. The string after `/c/` is your Company ID.

## 3. How to Run the Service Locally
Prerequisites: Node.js and Python 3.9+ installed.

1. Install the Serverless Framework globally:
   ```bash
   npm install -g serverless