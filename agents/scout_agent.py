"""
KARYA AGENCY - SCOUT AGENT
Finds potential clients in Karnataka automatically.
Runs every morning at 6 AM via n8n scheduler.
Sends leads to Telegram for owner approval.
Owner taps YES/NO. Scout sends outreach if YES.
"""

import os
import json
import requests
from datetime import datetime

# ─── CONFIG (fill these in SETUP) ───────────────────────────
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")
AIRTABLE_API_KEY = os.environ.get("AIRTABLE_API_KEY", "")
AIRTABLE_BASE_ID = os.environ.get("AIRTABLE_BASE_ID", "")

# ─── TARGET NICHES (Ramanagara area focus) ──────────────────
TARGET_NICHES = [
    "silk traders Ramanagara Karnataka",
    "coaching institutes Ramanagara",
    "medical clinics Ramanagara Karnataka",
    "real estate agents Ramanagara",
    "hotels lodges Ramanagara Karnataka",
    "wholesale businesses Ramanagara",
    "schools Ramanagara Karnataka",
]

# ─── GEMINI: Generate leads using AI ────────────────────────
def find_leads_with_ai(niche: str) -> list:
    """Ask Gemini to generate realistic business leads for a niche."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"
    
    prompt = f"""
    You are a business research assistant.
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
    ]
    """
    
    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
    
    try:
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        # Clean JSON from response
        text = text.strip().strip("```json").strip("```").strip()
        leads = json.loads(text)
        return leads
    except Exception as e:
        print(f"Gemini error for {niche}: {e}")
        return []


# ─── GEMINI: Generate personalized outreach message ─────────
def generate_outreach_message(lead: dict) -> str:
    """Generate a personalized outreach message for a lead."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"
    
    prompt = f"""
    Write a short WhatsApp/email outreach message for this prospect:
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
    - Sign as "Karya Agency, Ramanagara"
    - No spam words, no "I hope this email finds you well"
    
    Return ONLY the message text, nothing else.
    """
    
    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
    
    try:
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except Exception as e:
        print(f"Outreach generation error: {e}")
        return f"Hi {lead['owner_name']}, I help businesses like {lead['business_name']} automate WhatsApp replies. Free demo available. - Karya Agency"


# ─── TELEGRAM: Send approval request ────────────────────────
def send_approval_request(lead: dict, message: str, lead_index: int):
    """Send lead + message to Telegram for owner approval."""
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    
    text = f"""
🔍 NEW LEAD #{lead_index}

🏢 Business: {lead['business_name']}
👤 Owner: {lead['owner_name']}
📱 Phone: {lead['phone']}
📧 Email: {lead['email']}

❗ Problem: {lead['problem']}
✅ Solution: {lead['automation_benefit']}

📝 OUTREACH MESSAGE:
{message}

━━━━━━━━━━━━━━━━
Reply with:
✅ YES{lead_index} - Send this message
❌ NO{lead_index} - Skip this lead
"""
    
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": text,
        "parse_mode": "HTML"
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        print(f"Sent lead #{lead_index} to Telegram")
    except Exception as e:
        print(f"Telegram error: {e}")


# ─── AIRTABLE: Save lead to database ────────────────────────
def save_lead_to_airtable(lead: dict, message: str, status: str = "Pending Approval"):
    """Save lead record to Airtable for tracking."""
    url = f"https://api.airtable.com/v0/{AIRTABLE_BASE_ID}/Leads"
    headers = {
        "Authorization": f"Bearer {AIRTABLE_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "fields": {
            "Business Name": lead.get("business_name", ""),
            "Owner Name": lead.get("owner_name", ""),
            "Phone": lead.get("phone", ""),
            "Email": lead.get("email", ""),
            "Problem": lead.get("problem", ""),
            "Outreach Message": message,
            "Status": status,
            "Date Found": datetime.now().isoformat(),
            "Niche": lead.get("niche", ""),
        }
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        response.raise_for_status()
        print(f"Saved {lead['business_name']} to Airtable")
    except Exception as e:
        print(f"Airtable error: {e}")


# ─── MAIN: Run Scout Agent ───────────────────────────────────
def run_scout_agent():
    """Main function - runs every morning at 6 AM."""
    print(f"[{datetime.now()}] Scout Agent starting...")
    
    # Send start notification
    start_msg_url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    requests.post(start_msg_url, json={
        "chat_id": TELEGRAM_CHAT_ID,
        "text": "🤖 KARYA SCOUT AGENT\n6:00 AM - Finding leads for today...\n\nWill send you leads to approve shortly."
    })
    
    all_leads = []
    lead_index = 1
    
    # Search 3 niches per day (to stay within free API limits)
    import random
    daily_niches = random.sample(TARGET_NICHES, 3)
    
    for niche in daily_niches:
        print(f"Searching: {niche}")
        leads = find_leads_with_ai(niche)
        
        for lead in leads:
            lead["niche"] = niche
            message = generate_outreach_message(lead)
            
            # Send to Telegram for approval
            send_approval_request(lead, message, lead_index)
            
            # Save to Airtable
            save_lead_to_airtable(lead, message)
            
            all_leads.append({
                "index": lead_index,
                "lead": lead,
                "message": message
            })
            
            lead_index += 1
    
    # Summary message
    summary = f"""
✅ SCOUT DONE

Found {len(all_leads)} leads today.
Review each one above and reply YES# or NO#.

Approved leads will receive outreach automatically.
Check tonight's report for results.
    """
    
    requests.post(start_msg_url, json={
        "chat_id": TELEGRAM_CHAT_ID,
        "text": summary
    })
    
    print(f"Scout Agent complete. Found {len(all_leads)} leads.")


if __name__ == "__main__":
    run_scout_agent()
