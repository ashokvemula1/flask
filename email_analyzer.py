import re
import json
from datetime import datetime
from openai import OpenAI
from config import Config


class EmailAnalyzer:
    """Analyzes emails for entertainment spending using LLM"""

    # Common entertainment keywords
    ENTERTAINMENT_KEYWORDS = [
        'movie', 'cinema', 'film', 'theater', 'theatre',
        'concert', 'music', 'show', 'performance',
        'ticket', 'ticketmaster', 'eventbrite',
        'netflix', 'spotify', 'hulu', 'disney', 'prime video',
        'game', 'gaming', 'steam', 'playstation', 'xbox',
        'sports', 'stadium', 'match', 'tournament',
        'comedy', 'standup', 'stand-up',
        'subscription', 'streaming'
    ]

    ENTERTAINMENT_SENDERS = [
        'netflix', 'spotify', 'hulu', 'disney', 'amazon',
        'ticketmaster', 'eventbrite', 'fandango',
        'steam', 'playstation', 'xbox', 'nintendo',
        'youtube', 'apple music', 'pandora'
    ]

    def __init__(self):
        """Initialize the analyzer with OpenAI client"""
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)

    def is_entertainment_related(self, email_data):
        """
        Quick check if email might be entertainment related

        Args:
            email_data: Dict with email details

        Returns:
            Boolean indicating if email seems entertainment related
        """
        subject = email_data.get('subject', '').lower()
        sender = email_data.get('sender', '').lower()
        snippet = email_data.get('snippet', '').lower()

        # Check for keywords
        text_to_check = f"{subject} {sender} {snippet}"

        for keyword in self.ENTERTAINMENT_KEYWORDS:
            if keyword in text_to_check:
                return True

        for sender_keyword in self.ENTERTAINMENT_SENDERS:
            if sender_keyword in sender:
                return True

        return False

    def analyze_with_llm(self, email_data):
        """
        Use LLM to analyze if email is entertainment related and extract details

        Args:
            email_data: Dict with email details

        Returns:
            Dict with analysis results or None if not entertainment related
        """
        # Create prompt for LLM
        prompt = f"""
Analyze this email and determine if it's related to entertainment spending (movies, shows, concerts, music, games, sports, streaming services, etc.).

If it IS entertainment related, extract:
1. Category (movie, concert, streaming, gaming, sports, etc.)
2. Amount spent (if mentioned)
3. Currency (if mentioned)
4. Event/Item name
5. Date (if mentioned)
6. Duration/hours (if it's a time-based activity)

Email Subject: {email_data.get('subject', 'N/A')}
Email From: {email_data.get('sender', 'N/A')}
Email Snippet: {email_data.get('snippet', 'N/A')}

Respond in JSON format only:
{{
    "is_entertainment": true/false,
    "category": "movie/concert/streaming/gaming/sports/other",
    "subcategory": "specific type like 'action movie', 'rock concert', etc.",
    "amount": 0.0,
    "currency": "USD",
    "item_name": "name of event/item",
    "date": "YYYY-MM-DD or null",
    "duration_hours": 0.0,
    "confidence": 0.0-1.0
}}

If not entertainment related, return: {{"is_entertainment": false}}
"""

        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert at analyzing emails for entertainment spending. Always respond with valid JSON only."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=300
            )

            result_text = response.choices[0].message.content.strip()

            # Parse JSON response
            result = json.loads(result_text)

            return result if result.get('is_entertainment') else None

        except Exception as e:
            print(f"LLM Analysis error: {e}")
            return None

    def analyze_emails(self, emails):
        """
        Analyze a list of emails

        Args:
            emails: List of email data dicts

        Returns:
            Dict with analysis results
        """
        entertainment_emails = []
        total_analyzed = 0

        print(f"\nAnalyzing {len(emails)} emails...")

        for i, email in enumerate(emails):
            total_analyzed += 1

            # Quick filter first
            if not self.is_entertainment_related(email):
                continue

            # Deep analysis with LLM
            analysis = self.analyze_with_llm(email)

            if analysis and analysis.get('is_entertainment'):
                entertainment_emails.append({
                    'email': email,
                    'analysis': analysis
                })

            # Progress indicator
            if (i + 1) % 20 == 0:
                print(f"Analyzed {i + 1}/{len(emails)} emails... Found {len(entertainment_emails)} entertainment emails")

        print(f"\nAnalysis complete! Found {len(entertainment_emails)} entertainment-related emails out of {total_analyzed}")

        return self._generate_report(entertainment_emails)

    def _generate_report(self, entertainment_emails):
        """
        Generate spending report from analyzed emails

        Args:
            entertainment_emails: List of analyzed entertainment emails

        Returns:
            Dict with report data
        """
        report = {
            'total_emails': len(entertainment_emails),
            'total_spending': 0.0,
            'total_hours': 0.0,
            'by_category': {},
            'by_month': {},
            'top_items': [],
            'details': []
        }

        for item in entertainment_emails:
            analysis = item['analysis']

            category = analysis.get('category', 'other')
            amount = float(analysis.get('amount', 0))
            hours = float(analysis.get('duration_hours', 0))

            # Total spending and hours
            report['total_spending'] += amount
            report['total_hours'] += hours

            # By category
            if category not in report['by_category']:
                report['by_category'][category] = {
                    'count': 0,
                    'spending': 0.0,
                    'hours': 0.0
                }

            report['by_category'][category]['count'] += 1
            report['by_category'][category]['spending'] += amount
            report['by_category'][category]['hours'] += hours

            # Details
            report['details'].append({
                'subject': item['email'].get('subject'),
                'date': item['email'].get('date'),
                'category': category,
                'subcategory': analysis.get('subcategory', ''),
                'item_name': analysis.get('item_name', ''),
                'amount': amount,
                'currency': analysis.get('currency', 'USD'),
                'hours': hours
            })

        # Sort details by date (most recent first)
        report['details'].sort(key=lambda x: x.get('date', ''), reverse=True)

        # Top 10 items by spending
        report['top_items'] = sorted(
            report['details'],
            key=lambda x: x['amount'],
            reverse=True
        )[:10]

        return report

    def format_report_html(self, report):
        """
        Format report as HTML for email

        Args:
            report: Report dict

        Returns:
            HTML string
        """
        html = f"""
        <html>
        <head>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 800px;
                    margin: 0 auto;
                    padding: 20px;
                }}
                h1 {{
                    color: #2c3e50;
                    border-bottom: 3px solid #3498db;
                    padding-bottom: 10px;
                }}
                h2 {{
                    color: #34495e;
                    margin-top: 30px;
                }}
                .summary {{
                    background: #ecf0f1;
                    padding: 20px;
                    border-radius: 5px;
                    margin: 20px 0;
                }}
                .stat {{
                    font-size: 24px;
                    font-weight: bold;
                    color: #3498db;
                }}
                table {{
                    width: 100%;
                    border-collapse: collapse;
                    margin: 20px 0;
                }}
                th {{
                    background: #3498db;
                    color: white;
                    padding: 10px;
                    text-align: left;
                }}
                td {{
                    padding: 10px;
                    border-bottom: 1px solid #ddd;
                }}
                tr:hover {{
                    background: #f5f5f5;
                }}
                .footer {{
                    margin-top: 40px;
                    padding-top: 20px;
                    border-top: 2px solid #ddd;
                    color: #777;
                    font-size: 12px;
                }}
            </style>
        </head>
        <body>
            <h1>🎬 Your Entertainment Spending Report</h1>

            <div class="summary">
                <h2>Summary</h2>
                <p><strong>Total Entertainment Emails:</strong> <span class="stat">{report['total_emails']}</span></p>
                <p><strong>Total Spending:</strong> <span class="stat">${report['total_spending']:.2f}</span></p>
                <p><strong>Total Hours:</strong> <span class="stat">{report['total_hours']:.1f} hours</span></p>
            </div>

            <h2>Spending by Category</h2>
            <table>
                <tr>
                    <th>Category</th>
                    <th>Count</th>
                    <th>Total Spent</th>
                    <th>Hours</th>
                </tr>
        """

        for category, data in report['by_category'].items():
            html += f"""
                <tr>
                    <td>{category.title()}</td>
                    <td>{data['count']}</td>
                    <td>${data['spending']:.2f}</td>
                    <td>{data['hours']:.1f}h</td>
                </tr>
            """

        html += """
            </table>

            <h2>Top 10 Entertainment Expenses</h2>
            <table>
                <tr>
                    <th>Item</th>
                    <th>Category</th>
                    <th>Amount</th>
                    <th>Date</th>
                </tr>
        """

        for item in report['top_items']:
            html += f"""
                <tr>
                    <td>{item['item_name'] or item['subject'][:50]}</td>
                    <td>{item['category'].title()}</td>
                    <td>${item['amount']:.2f}</td>
                    <td>{item['date']}</td>
                </tr>
            """

        html += """
            </table>

            <div class="footer">
                <p>This report was automatically generated by Entertainment Spending Analyzer.</p>
                <p>Data is based on analysis of your email inbox for entertainment-related purchases and subscriptions.</p>
            </div>
        </body>
        </html>
        """

        return html
