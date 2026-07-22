# Security Policy for Karya Agency

## Supported Versions

| Version | Supported |
|---------|-----------|
| 1.x     | ✅ |

## Reporting a Vulnerability

This project handles API keys (Gemini, Razorpay, Telegram, Airtable).
If you discover a security issue, please open a GitHub Issue.

## Security Practices

- API keys are stored in environment variables, never in code
- `.env` files are gitignored
- Telegram bot tokens have restricted permissions
- All communication with external APIs is over HTTPS
