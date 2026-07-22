"""KARYA AGENCY - SCOUT AGENT

Finds potential clients in Karnataka automatically.
Runs every morning at 6 AM via n8n scheduler.
Sends leads to Telegram for owner approval.
"""

import json
import random
from datetime import datetime, timezone

import httpx

from .config import config

TARGET_NICHES: list[str] = [
    "silk traders Ramanagara Karnataka",
    "coaching institutes Ramanagara",
    "medical clinics Ramanagara Karnataka",
    "real estate agents Ramanagara",
    "hotels lodges Ramanagara Karnataka",
    "wholesale businesses Ramanagara",
    "schools Ramanagara Karnataka",
]


def _clean_json(text: str) -> str:
    return text.strip().removeprefix("```json").removeprefix("```").strip().removesuffix("```").strip()


def find_leads_with_ai(niche: str) -> list[dict]:
    """Ask Gemini to generate realistic business leads for a niche."""
    prompt = f"""You are a business research assistant.
Find 3 realistic small business leads in this niche: {niche}

For each business, provide:
- Business name (realistic Indian business name)
- Owner name (realistic Indian name)
- Phone format (Karnataka mobile number format)
- Email (guessed based on business name)
- Key problem they likely face (customer inquiries, lead management, etc.)
- Why WhatsApp automation would help them

Return ONLY a JSON array. No explanation. Example format:
[
  {{
    "business_name": "Sri Lakshmi Silk House",
    "owner_name": "Ramesh Kumar",
    "phone": "9876543210",
    "email": "srilaxmsilk@gmail.com",
    "problem": "Handles 50+ customer inquiries daily via WhatsApp manually",
    "automation_benefit": "Chatbot can auto-reply to price, availability, order queries 24/7"
  }}
]"""

    try:
        r = httpx.post(
            config.gemini_url,
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=30,
        )
        r.raise_for_status()
        text = r.json()["candidates"][0]["content"]["parts"][0]["text"]
        return json.loads(_clean_json(text))
    except Exception as e:
        print(f"Gemini error for {niche}: {e}")
        return []


def generate_outreach_message(lead: dict) -> str:
    """Generate a personalized outreach message for a lead."""
    prompt = f"""Write a short WhatsApp/email outreach message for this prospect:
Business: {lead['business_name']}
Owner: {lead['owner_name']}
Problem: {lead['problem']}
Benefit: {lead['automation_benefit']}

Rules:
- Max 5 lines
- Mention their specific problem
- Offer free 15-min demo
- Sound like a local person, not corporate
- Written in simple English (or mix of English/Kannada if appropriate)
- Sign as "{config.agency_name}, {config.agency_location}"
- No spam words, no "I hope this email finds you well"

Return ONLY the message text, nothing else."""

    try:
        r = httpx.post(
            config.gemini_url,
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=30,
        )
        r.raise_for_status()
        return r.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
    except Exception as e:
        print(f"Outreach generation error: {e}")
        return f"Hi {lead['owner_name']}, I help businesses like {lead['business_name']} automate WhatsApp replies. Free demo available. - {config.agency_name}"


def send_telegram(token: str, chat_id: str, text: str) -> None:
    """Send a message to Telegram."""
    try:
        httpx.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={"chat_id": chat_id, "text": text, "parse_mode": "HTML"},
            timeout=10,
        )
    except Exception as e:
        print(f"Telegram error: {e}")


def send_approval_request(lead: dict, message: str, lead_index: int) -> None:
    """Send lead + message to Telegram for owner approval."""
    text = (
        f"🔍 NEW LEAD #{lead_index}\n\n"
        f"🏢 Business: {lead['business_name']}\n"
        f"👤 Owner: {lead['owner_name']}\n"
        f"📱 Phone: {lead['phone']}\n"
        f"📧 Email: {lead['email']}\n\n"
        f"❗ Problem: {lead['problem']}\n"
        f"✅ Solution: {lead['automation_benefit']}\n\n"
        f"📝 OUTREACH MESSAGE:\n{message}\n\n"
        f"━━━━━━━━━━━━━━━━\n"
        f"Reply with:\n"
        f"✅ YES{lead_index} - Send this message\n"
        f"❌ NO{lead_index} - Skip this lead"
    )
    send_telegram(config.telegram_bot_token, config.telegram_chat_id, text)
    print(f"Sent lead #{lead_index} to Telegram")


def save_lead_to_airtable(lead: dict, message: str, status: str = "Pending Approval") -> None:
    """Save lead record to Airtable for tracking."""
    if not config.airtable_api_key or not config.airtable_base_id:
        return
    try:
        httpx.post(
            f"https://api.airtable.com/v0/{config.airtable_base_id}/Leads",
            headers={
                "Authorization": f"Bearer {config.airtable_api_key}",
                "Content-Type": "application/json",
            },
            json={
                "fields": {
                    "Business Name": lead.get("business_name", ""),
                    "Owner Name": lead.get("owner_name", ""),
                    "Phone": lead.get("phone", ""),
                    "Email": lead.get("email", ""),
                    "Problem": lead.get("problem", ""),
                    "Outreach Message": message,
                    "Status": status,
                    "Date Found": datetime.now(timezone.utc).isoformat(),
                    "Niche": lead.get("niche", ""),
                }
            },
            timeout=10,
        )
        print(f"Saved {lead['business_name']} to Airtable")
    except Exception as e:
        print(f"Airtable error: {e}")


def run_scout_agent() -> None:
    """Main function - runs every morning at 6 AM."""
    print(f"[{datetime.now()}] Scout Agent starting...")

    send_telegram(
        config.telegram_bot_token,
        config.telegram_chat_id,
        f"🤖 {config.agency_name.upper()} SCOUT AGENT\n6:00 AM - Finding leads for today...\n\nWill send you leads to approve shortly.",
    )

    all_leads: list[dict] = []
    lead_index = 1
    daily_niches = random.sample(TARGET_NICHES, 3)

    for niche in daily_niches:
        print(f"Searching: {niche}")
        leads = find_leads_with_ai(niche)
        for lead in leads:
            lead["niche"] = niche
            message = generate_outreach_message(lead)
            send_approval_request(lead, message, lead_index)
            save_lead_to_airtable(lead, message)
            all_leads.append({"index": lead_index, "lead": lead, "message": message})
            lead_index += 1

    send_telegram(
        config.telegram_bot_token,
        config.telegram_chat_id,
        f"✅ SCOUT DONE\n\nFound {len(all_leads)} leads today.\nReview each one above and reply YES# or NO#.\n\nApproved leads will receive outreach automatically.\nCheck tonight's report for results.",
    )
    print(f"Scout Agent complete. Found {len(all_leads)} leads.")


if __name__ == "__main__":
    run_scout_agent()
