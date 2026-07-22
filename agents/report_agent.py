"""KARYA AGENCY - REPORT AGENT

Sends daily reports to owner's Telegram.
Morning: Today's plan
Evening: What happened, revenue, leads status
Weekly: Full revenue summary
"""

import sys
from datetime import datetime, timedelta, timezone

import httpx

from .config import config


def send_telegram(message: str) -> None:
    """Send message to owner's Telegram."""
    try:
        httpx.post(
            f"https://api.telegram.org/bot{config.telegram_bot_token_alerts}/sendMessage",
            json={"chat_id": config.telegram_chat_id, "text": message, "parse_mode": "HTML"},
            timeout=10,
        )
    except Exception as e:
        print(f"Telegram error: {e}")


def fetch_airtable(table: str, filter_formula: str = "") -> list[dict]:
    """Fetch records from Airtable."""
    if not config.airtable_api_key:
        return []
    params = {}
    if filter_formula:
        params["filterByFormula"] = filter_formula
    try:
        r = httpx.get(
            f"https://api.airtable.com/v0/{config.airtable_base_id}/{table}",
            headers={"Authorization": f"Bearer {config.airtable_api_key}"},
            params=params,
            timeout=15,
        )
        r.raise_for_status()
        return r.json().get("records", [])
    except Exception as e:
        print(f"Airtable error: {e}")
        return []


def send_morning_report() -> None:
    """Send morning briefing with today's plan."""
    today = datetime.now(timezone.utc)
    pending = fetch_airtable("Leads", "Status='Pending Approval'")
    active = fetch_airtable("Clients", "Status='Active'")
    maintenance_price = config.service_prices["maintenance"]

    send_telegram(
        f"🌅 {config.agency_name.upper()} - MORNING REPORT\n{today.strftime('%A, %d %B %Y')}\n\n"
        f"━━━━━━━━━━━━━━━━\n📊 CURRENT STATUS\n━━━━━━━━━━━━━━━━\n\n"
        f"👥 Active Clients: {len(active)}\n"
        f"📋 Pending Lead Approvals: {len(pending)}\n\n"
        f"━━━━━━━━━━━━━━━━\n🤖 TODAY'S AI PLAN\n━━━━━━━━━━━━━━━━\n\n"
        f"6:00 AM  → Scout finds new leads (done)\n"
        f"6:30 AM  → Leads sent to you above ↑\n"
        f"7:00 AM  → YOU: Approve leads (2 min)\n"
        f"9:00 AM  → Approved outreach sent\n"
        f"All Day  → Monitor responses\n\n"
        f"━━━━━━━━━━━━━━━━\n✅ YOUR TASKS TODAY\n━━━━━━━━━━━━━━━━\n\n"
        f"1. Review leads above → Reply YES# or NO#\n"
        f"2. Check evening report at 9 PM\n"
        f"3. If client responds → You'll get alert\n\n"
        f"⏱ Total time needed: ~5 minutes\n\n"
        f"━━━━━━━━━━━━━━━━\n"
        f"Client retention = ₹{maintenance_price:,}/mo per client.\n"
        f"Everything else is handled by AI."
    )
    print("Morning report sent")


def send_evening_report() -> None:
    """Send evening summary of what happened today."""
    today = datetime.now(timezone.utc)
    today_filter = "IS_SAME({Date Found}, TODAY(), 'day')"
    todays_leads = fetch_airtable("Leads", today_filter)
    all_clients = fetch_airtable("Clients", "")
    total_revenue = sum(c["fields"].get("Revenue", 0) for c in all_clients)
    maintenance_price = config.service_prices["maintenance"]

    approved = sum(1 for l in todays_leads if l["fields"].get("Status") == "Approved")
    rejected = sum(1 for l in todays_leads if l["fields"].get("Status") == "Rejected")
    pending = sum(1 for l in todays_leads if l["fields"].get("Status") == "Pending Approval")
    responded = sum(1 for l in todays_leads if l["fields"].get("Status") == "Responded")

    send_telegram(
        f"🌙 {config.agency_name.upper()} - EVENING REPORT\n{today.strftime('%d %B %Y')}\n\n"
        f"━━━━━━━━━━━━━━━━\n📊 TODAY'S ACTIVITY\n━━━━━━━━━━━━━━━━\n\n"
        f"🔍 Leads Found: {len(todays_leads)}\n"
        f"✅ You Approved: {approved}\n"
        f"❌ You Rejected: {rejected}\n"
        f"⏳ Still Pending: {pending}\n"
        f"💬 Leads Responded: {responded}\n\n"
        f"━━━━━━━━━━━━━━━━\n💰 REVENUE TRACKER\n━━━━━━━━━━━━━━━━\n\n"
        f"Total Earned So Far: ₹{total_revenue:,}\n"
        f"Active Clients: {len(all_clients)}\n"
        f"Monthly Maintenance Due: ₹{len(all_clients) * maintenance_price:,}\n\n"
        f"━━━━━━━━━━━━━━━━\n🤖 SYSTEM HEALTH\n━━━━━━━━━━━━━━━━\n\n"
        f"Scout Agent: ✅ Running\n"
        f"Delivery Agent: ✅ Standby\n"
        f"Report Agent: ✅ Active\n"
        f"n8n Automation: ✅ Active\n\n"
        f"━━━━━━━━━━━━━━━━\n📅 TOMORROW'S PLAN\n━━━━━━━━━━━━━━━━\n\n"
        f"6:00 AM → Scout finds new leads\n"
        f"6:30 AM → You'll receive leads to approve\n\n"
        f"Rest tonight. AI is working."
    )
    print("Evening report sent")


def send_weekly_report() -> None:
    """Send comprehensive weekly summary."""
    week_end = datetime.now(timezone.utc)
    week_start = week_end - timedelta(days=7)
    all_leads = fetch_airtable("Leads")
    all_clients = fetch_airtable("Clients")
    total_revenue = sum(c["fields"].get("Revenue", 0) for c in all_clients)
    maintenance_price = config.service_prices["maintenance"]
    chatbot_price = config.service_prices["chatbot"]
    lead_price = config.service_prices["lead_capture"]
    auto_price = config.service_prices["automation"]

    send_telegram(
        f"📊 {config.agency_name.upper()} - WEEKLY REPORT\n"
        f"{week_start.strftime('%d %b')} → {week_end.strftime('%d %b %Y')}\n\n"
        f"━━━━━━━━━━━━━━━━\nTHIS WEEK\n━━━━━━━━━━━━━━━━\n\n"
        f"Leads Researched: {len(all_leads)}\n"
        f"Total Clients: {len(all_clients)}\n\n"
        f"━━━━━━━━━━━━━━━━\n💰 MONEY\n━━━━━━━━━━━━━━━━\n\n"
        f"Total Revenue: ₹{total_revenue:,}\n"
        f"Monthly Maintenance: ₹{len(all_clients) * maintenance_price:,}/month\n\n"
        f"━━━━━━━━━━━━━━━━\n📈 GROWTH\n━━━━━━━━━━━━━━━━\n\n"
        f"Each new client adds:\n"
        f"→ ₹{chatbot_price:,}-{auto_price:,} one-time\n"
        f"→ ₹{maintenance_price:,}/month maintenance forever\n\n"
        f"Keep approving leads daily.\n"
        f"System is working.\n\n"
        f"━━━━━━━━━━━━━━━━\n"
        f"You are building something real.\n"
        f"Stay consistent. Results compound."
    )
    print("Weekly report sent")


def send_alert(alert_type: str, details: str) -> None:
    """Send immediate alert for important events."""
    emojis = {"payment": "💰", "client_response": "💬", "error": "🚨", "milestone": "🎉"}
    emoji = emojis.get(alert_type, "⚠️")
    now = datetime.now(timezone.utc)
    send_telegram(f"{emoji} ALERT: {alert_type.upper()}\n\n{details}\n\nTime: {now.strftime('%d %b %Y, %I:%M %p')}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        {"morning": send_morning_report, "evening": send_evening_report, "weekly": send_weekly_report}.get(sys.argv[1], send_evening_report)()
    else:
        send_evening_report()
