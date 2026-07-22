"""Shared configuration for Karya Agency agents."""

import os
from dataclasses import dataclass, field


@dataclass
class Config:
    gemini_api_key: str = field(default_factory=lambda: os.environ.get("GEMINI_API_KEY", ""))
    telegram_bot_token: str = field(default_factory=lambda: os.environ.get("TELEGRAM_BOT_TOKEN", ""))
    telegram_bot_token_alerts: str = field(default_factory=lambda: os.environ.get("TELEGRAM_BOT_TOKEN_ALERTS", ""))
    telegram_chat_id: str = field(default_factory=lambda: os.environ.get("TELEGRAM_CHAT_ID", ""))
    airtable_api_key: str = field(default_factory=lambda: os.environ.get("AIRTABLE_API_KEY", ""))
    airtable_base_id: str = field(default_factory=lambda: os.environ.get("AIRTABLE_BASE_ID", ""))
    razorpay_key_id: str = field(default_factory=lambda: os.environ.get("RAZORPAY_KEY_ID", ""))
    razorpay_key_secret: str = field(default_factory=lambda: os.environ.get("RAZORPAY_KEY_SECRET", ""))

    agency_name: str = field(default_factory=lambda: os.environ.get("AGENCY_NAME", "Karya Agency"))
    agency_phone: str = field(default_factory=lambda: os.environ.get("AGENCY_PHONE", ""))
    agency_email: str = field(default_factory=lambda: os.environ.get("AGENCY_EMAIL", ""))
    agency_location: str = field(default_factory=lambda: os.environ.get("AGENCY_LOCATION", "Ramanagara, Karnataka"))

    service_prices: dict = field(default_factory=lambda: {
        "chatbot": int(os.environ.get("PRICE_CHATBOT", "3999")),
        "lead_capture": int(os.environ.get("PRICE_LEAD_CAPTURE", "5999")),
        "automation": int(os.environ.get("PRICE_AUTOMATION", "7999")),
        "maintenance": int(os.environ.get("PRICE_MAINTENANCE", "999")),
    })

    @property
    def gemini_url(self) -> str:
        return f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={self.gemini_api_key}"

    @property
    def has_required(self) -> bool:
        return all([self.gemini_api_key, self.telegram_bot_token, self.telegram_chat_id])


config = Config()
