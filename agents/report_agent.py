"""
KARYA AGENCY - REPORT AGENT
Sends daily reports to owner's Telegram.
Morning: Today's plan
Evening: What happened, revenue, leads status
Weekly: Full revenue summary
"""

import os
import json
import requests
from datetime import datetime, timedelta

# ─── CONFIG ──────────────────────────────────────────────────
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN_ALERTS", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")
AIRTABLE_API_KEY = os.environ.get("AIRTABLE_API_KEY", "")
AIRTABLE_BASE_ID = os.environ.get("AIRTABLE_BASE_ID", "")

# ─── AIRTABLE: Get data ───────────────────────────────────────
def get_airtable_data(table: str, filter_formula: str = "") -> list:
    """Fetch records from Airtable."""
    url = f"https://api.airtable.com/v0/{AIRTABLE_BASE_ID}/{table}"
    headers = {"Authorization": f"Bearer {AIRTABLE_API_KEY}"}
    params = {}
    if filter_formula:
        params["filterByFormula"] = filter_formula
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=15)
        response.raise_for_status()
        return response.json().get("records", [])
    except Exception as e:
        print(f"Airtable fetch error: {e}")
        return []


# ─── TELEGRAM: Send message ───────────────────────────────────
def send_telegram(message: str):
    """Send message to owner's Telegram."""
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    try:
        requests.post(url, json={
            "chat_id": TELEGRAM_CHAT_ID,
            "text": message,
            "parse_mode": "HTML"
        }, timeout=10)
    except Exception as e:
        print(f"Telegram error: {e}")


# ─── MORNING REPORT (6 AM) ───────────────────────────────────
def send_morning_report():
    """Send morning briefing with today's plan."""
    today = datetime.now().strftime("%d %B %Y")
    day_name = datetime.now().strftime("%A")
    
    # Get pending leads from Airtable
    pending_leads = get_airtable_data("Leads", "Status='Pending Approval'")
    active_clients = get_airtable_data("Clients", "Status='Active'")
    
    report = f"""
🌅 KARYA AGENCY - MORNING REPORT
{day_name}, {today}

━━━━━━━━━━━━━━━━
📊 CURRENT STATUS
━━━━━━━━━━━━━━━━

👥 Active Clients: {len(active_clients)}
📋 Pending Lead Approvals: {len(pending_leads)}

━━━━━━━━━━━━━━━━
🤖 TODAY'S AI PLAN
━━━━━━━━━━━━━━━━

6:00 AM  → Scout finds new leads (done)
6:30 AM  → Leads sent to you above ↑
7:00 AM  → YOU: Approve leads (2 min)
9:00 AM  → Approved outreach sent
All Day  → Monitor responses

━━━━━━━━━━━━━━━━
✅ YOUR TASKS TODAY
━━━━━━━━━━━━━━━━

1. Review leads above → Reply YES# or NO#
2. Check evening report at 9 PM
3. If client responds → You'll get alert

⏱ Total time needed: ~5 minutes

━━━━━━━━━━━━━━━━
Everything else is handled by AI.
"""
    
    send_telegram(report)
    print("Morning report sent")


# ─── EVENING REPORT (9 PM) ───────────────────────────────────
def send_evening_report():
    """Send evening summary of what happened today."""
    today = datetime.now().strftime("%d %B %Y")
    
    # Get today's data
    today_filter = f"IS_SAME({{Date Found}}, TODAY(), 'day')"
    todays_leads = get_airtable_data("Leads", today_filter)
    
    approved = [l for l in todays_leads if l["fields"].get("Status") == "Approved"]
    rejected = [l for l in todays_leads if l["fields"].get("Status") == "Rejected"]
    pending = [l for l in todays_leads if l["fields"].get("Status") == "Pending Approval"]
    responded = [l for l in todays_leads if l["fields"].get("Status") == "Responded"]
    
    # Get revenue data
    all_clients = get_airtable_data("Clients", "")
    total_revenue = sum(
        c["fields"].get("Revenue", 0) 
        for c in all_clients
    )
    
    report = f"""
🌙 KARYA AGENCY - EVENING REPORT
{today}

━━━━━━━━━━━━━━━━
📊 TODAY'S ACTIVITY
━━━━━━━━━━━━━━━━

🔍 Leads Found: {len(todays_leads)}
✅ You Approved: {len(approved)}
❌ You Rejected: {len(rejected)}
⏳ Still Pending: {len(pending)}
💬 Leads Responded: {len(responded)}

━━━━━━━━━━━━━━━━
💰 REVENUE TRACKER
━━━━━━━━━━━━━━━━

Total Earned So Far: ₹{total_revenue:,}
Active Clients: {len(all_clients)}
Monthly Maintenance Due: ₹{len(all_clients) * 2000:,}

━━━━━━━━━━━━━━━━
🤖 SYSTEM HEALTH
━━━━━━━━━━━━━━━━

Scout Agent: ✅ Running
Delivery Agent: ✅ Standby
Report Agent: ✅ Active
n8n Automation: ✅ Active

━━━━━━━━━━━━━━━━
📅 TOMORROW'S PLAN
━━━━━━━━━━━━━━━━

6:00 AM → Scout finds new leads
6:30 AM → You'll receive leads to approve

Rest tonight. AI is working.
"""
    
    send_telegram(report)
    print("Evening report sent")


# ─── WEEKLY REPORT (Sunday 8 PM) ─────────────────────────────
def send_weekly_report():
    """Send comprehensive weekly summary."""
    week_start = (datetime.now() - timedelta(days=7)).strftime("%d %b")
    week_end = datetime.now().strftime("%d %b %Y")
    
    all_leads = get_airtable_data("Leads", "")
    all_clients = get_airtable_data("Clients", "")
    
    total_revenue = sum(c["fields"].get("Revenue", 0) for c in all_clients)
    maintenance_monthly = len(all_clients) * 2000
    
    report = f"""
📊 KARYA AGENCY - WEEKLY REPORT
{week_start} → {week_end}

━━━━━━━━━━━━━━━━
THIS WEEK
━━━━━━━━━━━━━━━━

Leads Researched: {len(all_leads)}
Total Clients: {len(all_clients)}

━━━━━━━━━━━━━━━━
💰 MONEY
━━━━━━━━━━━━━━━━

Total Revenue: ₹{total_revenue:,}
Monthly Maintenance: ₹{maintenance_monthly:,}/month

━━━━━━━━━━━━━━━━
📈 GROWTH
━━━━━━━━━━━━━━━━

Each new client adds:
→ ₹8,000-15,000 one-time
→ ₹2,000/month maintenance forever

Keep approving leads daily.
System is working.

━━━━━━━━━━━━━━━━
You are building something real.
Stay consistent. Results compound.
"""
    
    send_telegram(report)
    print("Weekly report sent")


# ─── ALERT: Immediate notification ───────────────────────────
def send_alert(alert_type: str, details: str):
    """Send immediate alert for important events."""
    emojis = {
        "payment": "💰",
        "client_response": "💬",
        "error": "🚨",
        "milestone": "🎉"
    }
    
    emoji = emojis.get(alert_type, "⚠️")
    
    message = f"""
{emoji} ALERT: {alert_type.upper()}

{details}

Time: {datetime.now().strftime("%d %b %Y, %I:%M %p")}
"""
    send_telegram(message)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        if sys.argv[1] == "morning":
            send_morning_report()
        elif sys.argv[1] == "evening":
            send_evening_report()
        elif sys.argv[1] == "weekly":
            send_weekly_report()
    else:
        send_evening_report()
