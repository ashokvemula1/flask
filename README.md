# 🎬 Entertainment Spending Analyzer

A Flask web application that analyzes your Gmail inbox to discover your entertainment spending patterns using AI.

## What It Does

- 🔐 Secure Google OAuth login
- 📧 Reads your Gmail (readonly access)
- 🤖 AI-powered analysis using OpenAI
- 📊 Detailed spending reports by category
- 📨 Email reports directly to you
- 💰 Track spending on movies, concerts, streaming, gaming, sports, and more!

## Quick Start

### Prerequisites
- Python 3.8+
- Google Account
- OpenAI API key

### Installation

1. **Clone and navigate to directory**
```bash
cd flask
```

2. **Create virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your credentials (see SETUP_GUIDE.md)
```

5. **Run the application**
```bash
python app.py
```

6. **Open browser**
```
http://localhost:5000
```

## Complete Setup Guide

**New to coding? No problem!**

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for step-by-step instructions including:
- Google Cloud Console setup
- Gmail API configuration
- OAuth consent screen setup
- OpenAI API key setup
- Troubleshooting tips

## Features

### Authentication
- Google OAuth 2.0 integration
- Secure credential handling
- Session management

### Email Analysis
- Fetches emails from specified time period
- AI-powered entertainment detection
- Extracts spending amounts and categories

### Categories Tracked
- 🎬 Movies & Cinema
- 🎵 Music & Concerts
- 📺 Streaming Services (Netflix, Spotify, etc.)
- 🎮 Gaming
- ⚽ Sports Events
- 🎭 Theater & Shows

### Reports
- Total spending summary
- Breakdown by category
- Time-based analysis
- Top expenses
- HTML email reports
- JSON export

## Project Structure

```
flask/
├── app.py                 # Main Flask application
├── config.py             # Configuration
├── gmail_service.py      # Gmail API integration
├── email_analyzer.py     # AI analysis logic
├── requirements.txt      # Dependencies
├── .env.example         # Environment template
├── templates/           # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── dashboard.html
│   └── report.html
├── SETUP_GUIDE.md       # Detailed setup instructions
└── README.md            # This file
```

## Technologies Used

- **Backend**: Flask (Python)
- **Authentication**: Google OAuth 2.0
- **Email**: Gmail API
- **AI**: OpenAI GPT-3.5-turbo
- **Frontend**: HTML, CSS, JavaScript

## API Keys Required

1. **Google OAuth Credentials**
   - Get from: [Google Cloud Console](https://console.cloud.google.com/)
   - Required scopes: gmail.readonly, userinfo.email, userinfo.profile

2. **OpenAI API Key**
   - Get from: [OpenAI Platform](https://platform.openai.com/api-keys)
   - Uses GPT-3.5-turbo for analysis

## Cost Estimation

- **Gmail API**: Free (generous quotas)
- **OpenAI API**: ~$0.002 per email analyzed
  - 500 emails ≈ $1.00
  - 2000 emails/month ≈ $4.00

## Security & Privacy

- ✅ Read-only Gmail access (never modifies/deletes)
- ✅ Credentials stored in session only
- ✅ No permanent data storage
- ✅ OAuth 2.0 standard
- ✅ Environment-based configuration

## Usage

1. **Login**: Click "Login with Google" and authorize access
2. **Configure**: Set number of emails and time period
3. **Analyze**: Click "Start Analysis" and wait for AI processing
4. **Review**: View detailed spending report
5. **Export**: Download JSON or receive email report

## Troubleshooting

### Common Issues

- **Redirect URI mismatch**: Check OAuth redirect URI in Google Cloud Console
- **Access blocked**: Add yourself as test user in OAuth consent screen
- **API errors**: Verify API keys in .env file
- **Port in use**: Change port in app.py

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed troubleshooting.

## Development

### Running in Development Mode
```bash
python app.py  # Debug mode enabled by default
```

### Configuration
Edit `config.py` to adjust:
- Session settings
- Gmail API limits
- OAuth scopes

## Future Enhancements

Ideas for improvement:
- 📈 Add charts and visualizations
- 📅 Monthly comparison reports
- 💵 Budget tracking and alerts
- 🔔 Subscription detection
- 📊 Export to CSV/Excel
- 🌐 Deploy to cloud (Heroku, AWS, etc.)

## License

MIT License - See LICENSE file for details

---

**Happy analyzing! 🎉**
