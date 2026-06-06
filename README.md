# Shopee Seller Dashboard - LINE Notification (Proof of Concept)

A simple web application for sending notifications to LINE accounts using the LINE Messaging API. This is Step 1 of a comprehensive Shopee seller dashboard project.

## Tech Stack

- **Backend**: Python (Flask)
- **Frontend**: HTML/CSS with Bootstrap 5
- **API**: LINE Messaging API (Push Message)
- **Security**: python-dotenv for environment variable management

## Prerequisites

1. Python 3.8 or higher installed
2. A LINE Developers account with:
   - A Messaging API channel
   - Channel Access Token
   - Target User ID (to receive messages)

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

1. Copy the example environment file:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` and add your LINE credentials:
   ```
   LINE_CHANNEL_ACCESS_TOKEN=your_actual_channel_access_token
   LINE_USER_ID=your_target_user_id
   ```

### 3. Get LINE Credentials

To obtain your LINE credentials:

1. Go to [LINE Developers Console](https://developers.line.biz/console/)
2. Create a new channel (Messaging API)
3. Get your **Channel Access Token** from the channel settings
4. To get your User ID, you can:
   - Use the LINE Messaging API webhook to receive user IDs when users message your bot
   - Or use a tool like Postman to call the API endpoint

### 4. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Usage

1. Open your browser and navigate to `http://localhost:5000`
2. Enter your message in the textarea
3. Click "Send Notification"
4. The message will be sent to your LINE account

## Project Structure

```
Shopee/
├── app.py                 # Flask backend with LINE API integration
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment variables
├── .env                  # Your actual credentials (not in git)
├── templates/
│   └── index.html       # Frontend form with Bootstrap 5
└── README.md            # This file
```

## Security Notes

- Never commit `.env` to version control
- Keep your Channel Access Token secure
- In production, use a proper secret key for Flask sessions
- Consider adding rate limiting for the notification endpoint

## Next Steps (Future Expansion)

This PoC can be expanded into a full Shopee dashboard with:
- Order management
- Product inventory tracking
- Sales analytics
- Customer notifications
- Automated alerts for orders, stock levels, etc.

## Troubleshooting

**Error: "LINE_CHANNEL_ACCESS_TOKEN or LINE_USER_ID not configured"**
- Ensure your `.env` file exists and contains valid credentials

**Error: "Failed to send notification"**
- Verify your Channel Access Token is valid and not expired
- Ensure the User ID is correct
- Check that your LINE channel is properly configured in the LINE Developers Console
