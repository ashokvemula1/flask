import os
import json
from flask import Flask, render_template, redirect, url_for, session, request, jsonify
from google_auth_oauthlib.flow import Flow
from google.oauth2.credentials import Credentials
from config import Config
from gmail_service import GmailService
from email_analyzer import EmailAnalyzer

app = Flask(__name__)
app.config.from_object(Config)

# Disable HTTPS requirement for local development
os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html', logged_in='credentials' in session)


@app.route('/login')
def login():
    """Initiate Google OAuth flow"""
    flow = Flow.from_client_config(
        {
            "web": {
                "client_id": Config.GOOGLE_CLIENT_ID,
                "client_secret": Config.GOOGLE_CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [f"{Config.APP_URL}/oauth2callback"]
            }
        },
        scopes=Config.SCOPES
    )

    flow.redirect_uri = url_for('oauth2callback', _external=True)

    authorization_url, state = flow.authorization_url(
        access_type='offline',
        include_granted_scopes='true',
        prompt='consent'
    )

    session['state'] = state
    return redirect(authorization_url)


@app.route('/oauth2callback')
def oauth2callback():
    """Handle OAuth callback"""
    state = session.get('state')

    flow = Flow.from_client_config(
        {
            "web": {
                "client_id": Config.GOOGLE_CLIENT_ID,
                "client_secret": Config.GOOGLE_CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [f"{Config.APP_URL}/oauth2callback"]
            }
        },
        scopes=Config.SCOPES,
        state=state
    )

    flow.redirect_uri = url_for('oauth2callback', _external=True)

    # Get the authorization response
    authorization_response = request.url
    flow.fetch_token(authorization_response=authorization_response)

    # Store credentials in session
    credentials = flow.credentials
    session['credentials'] = {
        'token': credentials.token,
        'refresh_token': credentials.refresh_token,
        'token_uri': credentials.token_uri,
        'client_id': credentials.client_id,
        'client_secret': credentials.client_secret,
        'scopes': credentials.scopes
    }

    return redirect(url_for('dashboard'))


@app.route('/dashboard')
def dashboard():
    """Dashboard page"""
    if 'credentials' not in session:
        return redirect(url_for('index'))

    # Get user email
    gmail_service = GmailService(session['credentials'])
    user_email = gmail_service.get_user_email()

    return render_template('dashboard.html', user_email=user_email)


@app.route('/analyze', methods=['POST'])
def analyze():
    """Start email analysis"""
    if 'credentials' not in session:
        return jsonify({'error': 'Not authenticated'}), 401

    try:
        # Get parameters
        max_emails = int(request.form.get('max_emails', 200))
        days_back = int(request.form.get('days_back', 365))

        # Initialize services
        gmail_service = GmailService(session['credentials'])
        analyzer = EmailAnalyzer()

        # Fetch emails
        print(f"Fetching up to {max_emails} emails from the last {days_back} days...")
        messages = gmail_service.fetch_emails(max_results=max_emails, days_back=days_back)

        # Parse emails
        print("Parsing emails...")
        emails = [gmail_service.parse_email(msg) for msg in messages]

        # Analyze emails
        print("Analyzing emails for entertainment content...")
        report = analyzer.analyze_emails(emails)

        # Store report in session
        session['report'] = report

        return jsonify({
            'success': True,
            'total_emails': len(emails),
            'entertainment_emails': report['total_emails']
        })

    except Exception as e:
        print(f"Error during analysis: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/report')
def report():
    """Display analysis report"""
    if 'credentials' not in session:
        return redirect(url_for('index'))

    if 'report' not in session:
        return redirect(url_for('dashboard'))

    report_data = session['report']
    return render_template('report.html', report=report_data)


@app.route('/send-report', methods=['POST'])
def send_report():
    """Send report via email"""
    if 'credentials' not in session:
        return jsonify({'error': 'Not authenticated'}), 401

    if 'report' not in session:
        return jsonify({'error': 'No report available'}), 400

    try:
        gmail_service = GmailService(session['credentials'])
        analyzer = EmailAnalyzer()

        # Get user email
        user_email = gmail_service.get_user_email()

        # Format report as HTML
        report_data = session['report']
        html_report = analyzer.format_report_html(report_data)

        # Send email
        subject = "Your Entertainment Spending Report"
        gmail_service.send_email(user_email, subject, html_report)

        return jsonify({'success': True, 'message': f'Report sent to {user_email}'})

    except Exception as e:
        print(f"Error sending report: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('index'))


@app.route('/export-json')
def export_json():
    """Export report as JSON"""
    if 'report' not in session:
        return jsonify({'error': 'No report available'}), 400

    return jsonify(session['report'])


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
