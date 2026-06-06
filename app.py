import os
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv
import requests

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# LINE Messaging API configuration
LINE_CHANNEL_ACCESS_TOKEN = os.environ.get('LINE_CHANNEL_ACCESS_TOKEN')
LINE_USER_ID = os.environ.get('LINE_USER_ID')
LINE_API_URL = 'https://api.line.me/v2/bot/message/push'


def send_line_message(message):
    """
    Send a push message to a LINE user using LINE Messaging API.
    
    Args:
        message (str): The text message to send
        
    Returns:
        tuple: (success: bool, response: dict/str)
    """
    if not LINE_CHANNEL_ACCESS_TOKEN or not LINE_USER_ID:
        return False, "LINE_CHANNEL_ACCESS_TOKEN or LINE_USER_ID not configured"
    
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {LINE_CHANNEL_ACCESS_TOKEN}'
    }
    
    data = {
        'to': LINE_USER_ID,
        'messages': [
            {
                'type': 'text',
                'text': message
            }
        ]
    }
    
    try:
        response = requests.post(LINE_API_URL, headers=headers, json=data)
        response.raise_for_status()
        return True, response.json()
    except requests.exceptions.RequestException as e:
        return False, str(e)


@app.route('/')
def index():
    """Render the main page with the notification form."""
    return render_template('index.html')


@app.route('/send', methods=['POST'])
def send_notification():
    """Handle form submission and send LINE notification."""
    message = request.form.get('message', '').strip()
    
    if not message:
        flash('Please enter a message.', 'danger')
        return redirect(url_for('index'))
    
    success, result = send_line_message(message)
    
    if success:
        flash('Notification sent successfully!', 'success')
    else:
        flash(f'Failed to send notification: {result}', 'danger')
    
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
