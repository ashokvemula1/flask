# Entertainment Spending Analyzer - Complete Setup Guide

This guide will walk you through setting up the Entertainment Spending Analyzer from scratch. Don't worry if you're new to coding - I'll explain every step!

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Google Cloud Console Setup](#google-cloud-console-setup)
3. [Gmail API Configuration](#gmail-api-configuration)
4. [OpenAI API Setup](#openai-api-setup)
5. [Local Installation](#local-installation)
6. [Running the Application](#running-the-application)
7. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before starting, make sure you have:
- A Google account (Gmail)
- Python 3.8 or higher installed on your computer
- Basic familiarity with command line/terminal

### Check Python Version
Open your terminal/command prompt and run:
```bash
python --version
# or
python3 --version
```

If Python is not installed, download it from [python.org](https://www.python.org/downloads/)

---

## Google Cloud Console Setup

### Step 1: Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click on the project dropdown at the top
3. Click "New Project"
4. Enter a project name: `entertainment-analyzer`
5. Click "Create"
6. Wait for the project to be created (takes a few seconds)

### Step 2: Enable Gmail API

1. Make sure your new project is selected (check the top bar)
2. In the left sidebar, click "APIs & Services" > "Library"
3. Search for "Gmail API"
4. Click on "Gmail API"
5. Click the blue "Enable" button
6. Wait for it to enable (takes a few seconds)

### Step 3: Configure OAuth Consent Screen

1. Go to "APIs & Services" > "OAuth consent screen"
2. Select "External" user type (unless you have a Google Workspace account)
3. Click "Create"

4. Fill in the App Information:
   - **App name**: Entertainment Spending Analyzer
   - **User support email**: Your email address
   - **Developer contact email**: Your email address
   - Leave other fields as default

5. Click "Save and Continue"

6. On the "Scopes" page:
   - Click "Add or Remove Scopes"
   - Search for and add these scopes:
     - `userinfo.email`
     - `userinfo.profile`
     - `gmail.readonly`
   - Click "Update"
   - Click "Save and Continue"

7. On "Test users" page:
   - Click "Add Users"
   - Enter your Gmail address
   - Click "Add"
   - Click "Save and Continue"

8. Review and click "Back to Dashboard"

### Step 4: Create OAuth 2.0 Credentials

1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "OAuth client ID"
3. Select "Web application" as application type
4. Name it: "Entertainment Analyzer Web"

5. Add Authorized redirect URIs:
   - Click "Add URI"
   - Enter: `http://localhost:5000/oauth2callback`
   - Click "Create"

6. **Important!** A dialog will appear with your credentials:
   - **Client ID**: Looks like `xxxxx.apps.googleusercontent.com`
   - **Client Secret**: Random string
   - **Copy both** - you'll need them in a moment!

---

## Gmail API Scope Approval

### Understanding Scopes

The application needs these permissions:
- **gmail.readonly**: Read your emails (never modify or delete)
- **userinfo.email**: Get your email address
- **userinfo.profile**: Get your name

### Testing Your Account

Since your app is in "Testing" mode:
1. Only test users (you added yourself earlier) can use it
2. You can add up to 100 test users
3. No need for Google verification for personal use

### Moving to Production (Optional)

If you want to publish this app publicly later:
1. Go to OAuth consent screen
2. Click "Publish App"
3. Follow Google's verification process
4. This is NOT needed for personal use!

---

## OpenAI API Setup

### Step 1: Create OpenAI Account

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Go to [API Keys](https://platform.openai.com/api-keys)

### Step 2: Create API Key

1. Click "Create new secret key"
2. Give it a name: "Entertainment Analyzer"
3. Click "Create"
4. **Copy the key immediately** - you won't see it again!
5. Key looks like: `sk-...`

### Step 3: Add Credits

1. Go to "Billing" in the left sidebar
2. Add a payment method
3. Add at least $5 in credits
4. The app uses GPT-3.5-turbo which costs about $0.002 per email analyzed
5. Analyzing 500 emails ≈ $1

---

## Local Installation

### Step 1: Download/Clone the Project

If you have the project folder, navigate to it in terminal:
```bash
cd /path/to/flask
```

### Step 2: Create Virtual Environment

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install all required packages (Flask, Google APIs, OpenAI, etc.)

### Step 4: Configure Environment Variables

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Open `.env` file in a text editor

3. Fill in your credentials:
```env
GOOGLE_CLIENT_ID=your_client_id_from_google_cloud.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your_client_secret_from_google_cloud

OPENAI_API_KEY=sk-your_openai_key_here

FLASK_SECRET_KEY=any_random_long_string_here

APP_URL=http://localhost:5000
```

**Tips for FLASK_SECRET_KEY:**
- Make it random and long (20+ characters)
- Example: `my-super-secret-key-2024-xyz-123`
- Or generate one:
  ```bash
  python -c "import secrets; print(secrets.token_hex(32))"
  ```

---

## Running the Application

### Step 1: Start the Flask Server

Make sure your virtual environment is activated, then:

```bash
python app.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
 * Running on http://127.0.0.1:5000
```

### Step 2: Open in Browser

1. Open your web browser
2. Go to: `http://localhost:5000`
3. You should see the welcome page!

### Step 3: Login and Analyze

1. Click "Login with Google"
2. Select your Google account
3. **Important**: You'll see a warning "Google hasn't verified this app"
   - This is normal for testing mode
   - Click "Advanced"
   - Click "Go to Entertainment Analyzer (unsafe)" - it's safe, it's your app!
4. Review permissions and click "Continue"
5. You'll be redirected to the dashboard

### Step 4: Run Analysis

1. Set number of emails to analyze (start with 100-200 for testing)
2. Set days to look back (365 = 1 year)
3. Click "Start Analysis"
4. Wait for analysis to complete (may take 2-5 minutes)
5. View your report!

### Step 5: Get Report via Email

1. On the report page, click "Email Report to Me"
2. Check your Gmail inbox
3. You'll receive a nicely formatted HTML report

---

## Troubleshooting

### Issue: "Redirect URI mismatch" error

**Solution:**
1. Go to Google Cloud Console > Credentials
2. Edit your OAuth client
3. Make sure `http://localhost:5000/oauth2callback` is in Authorized redirect URIs
4. Make sure there's no trailing slash
5. Save and try again

### Issue: "Access blocked: This app's request is invalid"

**Solution:**
1. Check that Gmail API is enabled in Google Cloud Console
2. Verify OAuth consent screen is configured
3. Make sure you added yourself as a test user
4. Check that all required scopes are added

### Issue: OpenAI API error

**Solution:**
1. Verify API key is correct in `.env` file
2. Check you have credits in your OpenAI account
3. Make sure key starts with `sk-`

### Issue: "ModuleNotFoundError"

**Solution:**
1. Make sure virtual environment is activated
2. Run: `pip install -r requirements.txt` again

### Issue: Port 5000 already in use

**Solution:**
Change the port in `app.py` (last line):
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
```

Then use `http://localhost:5001` in browser and Google OAuth redirect URI

---

## Understanding the Code

### Project Structure
```
flask/
├── app.py                  # Main Flask application
├── config.py              # Configuration settings
├── gmail_service.py       # Gmail API wrapper
├── email_analyzer.py      # AI analysis logic
├── requirements.txt       # Python dependencies
├── .env                   # Your secret credentials (not in git)
├── .env.example          # Template for credentials
├── templates/            # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── dashboard.html
│   └── report.html
└── SETUP_GUIDE.md        # This file
```

### How It Works

1. **Authentication (app.py)**
   - Uses Google OAuth 2.0 for login
   - Requests Gmail readonly permission
   - Stores credentials in Flask session

2. **Email Fetching (gmail_service.py)**
   - Connects to Gmail API
   - Fetches emails from specified time period
   - Parses email content (subject, sender, body)

3. **AI Analysis (email_analyzer.py)**
   - Filters emails using keywords
   - Uses OpenAI GPT-3.5 to analyze each email
   - Extracts: category, amount, date, duration
   - Generates spending report

4. **Report Generation**
   - Aggregates spending by category
   - Creates visualizations
   - Formats as HTML
   - Sends via Gmail API

---

## Next Steps

### Improving Accuracy

1. **Add more keywords** in `email_analyzer.py`:
   ```python
   ENTERTAINMENT_KEYWORDS = [
       'movie', 'cinema', # ... add more
   ]
   ```

2. **Adjust LLM prompt** in `email_analyzer.py`:
   - Modify the prompt in `analyze_with_llm()` method
   - Add specific categories you want to track

3. **Increase email limit**:
   - In `config.py`, change `MAX_EMAILS_TO_FETCH`

### Adding Features

Some ideas for enhancement:
- Add charts/graphs to report
- Compare spending across months
- Set spending alerts
- Export to CSV/Excel
- Add budget tracking
- Include subscription detection

---

## Cost Estimation

### OpenAI API Costs
- **Model**: GPT-3.5-turbo
- **Cost**: ~$0.002 per email analyzed
- **Example**: 500 emails = $1.00
- **Monthly**: Analyzing 2000 emails/month = $4

### Gmail API
- **Free!** Up to 1 billion quota units per day
- Reading emails: 5 units per message
- You'd need to read 200 million emails to hit the limit

---

## Security Best Practices

1. **Never commit `.env` file** - it contains secrets!
2. **Don't share your OAuth credentials**
3. **Keep your OpenAI API key private**
4. **For production**:
   - Use HTTPS
   - Set `OAUTHLIB_INSECURE_TRANSPORT=0`
   - Use a proper database for sessions
   - Add rate limiting

---

## Getting Help

If you run into issues:

1. Check the error message carefully
2. Review this guide's troubleshooting section
3. Check Google Cloud Console for API status
4. Verify all credentials are correct in `.env`

Common error messages:
- `invalid_client`: Wrong Client ID/Secret
- `redirect_uri_mismatch`: OAuth redirect URI not configured
- `insufficient_scope`: Missing Gmail API scope
- `quota_exceeded`: Too many API calls (wait a bit)

---

## Conclusion

Congratulations! You've built a complete web application that:
- ✅ Authenticates with Google OAuth
- ✅ Reads Gmail using official API
- ✅ Analyzes emails with AI
- ✅ Generates detailed reports
- ✅ Sends reports via email

This is a real-world application using modern technologies. You're no longer just learning basics - you're building production-ready software!

Keep experimenting and building! 🚀
