# Shiv Stone Leads Search — Stage 3

## What changed
- Stage 1 lead CRM remains.
- Stage 2 Google/Bing search-query helper remains.
- Stage 3 adds a backend connector for public web prospect discovery using Google Programmable Search Engine (Custom Search JSON API).
- Prospects can be reviewed and pre-filled into the existing lead form.

## Important: not a zero-setup / guaranteed free crawler
The frontend is static, but automatic web search requires a backend and a permitted search provider. This project uses Google Custom Search JSON API credentials. Provider access, quotas, billing and free eligibility can change; check the provider's current terms and pricing before enabling it. No 100-leads/day guarantee. Returned items are prospects, not confirmed buyers. This backend does not prove buying intent and does not automatically harvest email/phone contacts.

## Deploy backend (Android phone)
1. Upload the `backend` folder and `render.yaml` to your GitHub repository (keep `backend/main.py`, `backend/requirements.txt` paths).
2. Open https://render.com/ and create/login to an account.
3. Create a new Web Service from your GitHub repository. If using the included `render.yaml`, choose Blueprint and select the repository.
4. Set service root directory to `backend` if creating manually.
5. Build command: `pip install -r requirements.txt`
6. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
7. Add environment variables on the server only:
   - `GOOGLE_CSE_API_KEY`
   - `GOOGLE_CSE_CX`
8. Get the deployed service URL and open `/health`. It should return `status: ok` and `search_configured: true`.
9. In the Shiv Stone Leads Search app, enter the backend URL in “Secure backend URL” and tap “Save Backend URL”.

## Google search setup
Create/configure a Google Programmable Search Engine and obtain its Search Engine ID (CX), then enable the Custom Search JSON API and create an API key in Google Cloud. Follow Google's current documentation and verify current pricing/quotas. Never put the API key in `index.html`, GitHub, screenshots or the mobile app. Store it only as a server environment variable.

## Use
1. Select country, buyer type and product.
2. Tap “Run Automatic Buyer Search”.
3. Open each result's source website and verify it.
4. Tap “Review & Add Lead”, check details, then save the lead.

## Privacy and compliance
Search public business pages only. Respect provider terms, robots instructions, privacy rules and anti-spam laws. Do not send bulk unsolicited messages. Confirm contact details from the business's own public website before use.

## Storage
Lead records still use local browser storage on the current device/browser. This is not cloud sync. Export JSON backup regularly.
