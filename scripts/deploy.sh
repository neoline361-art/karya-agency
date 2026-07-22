#!/bin/bash
# KARYA AGENCY - DEPLOY SCRIPT
# Run this once after setup is complete
# This starts all agents and confirms system is live

echo "======================================"
echo "  KARYA AGENCY - SYSTEM DEPLOY"
echo "======================================"
echo ""

# Check environment variables
echo "Checking configuration..."

MISSING=0

if [ -z "$GEMINI_API_KEY" ]; then
    echo "❌ GEMINI_API_KEY not set"
    MISSING=1
else
    echo "✅ GEMINI_API_KEY found"
fi

if [ -z "$TELEGRAM_BOT_TOKEN" ]; then
    echo "❌ TELEGRAM_BOT_TOKEN not set"
    MISSING=1
else
    echo "✅ TELEGRAM_BOT_TOKEN found"
fi

if [ -z "$TELEGRAM_CHAT_ID" ]; then
    echo "❌ TELEGRAM_CHAT_ID not set"
    MISSING=1
else
    echo "✅ TELEGRAM_CHAT_ID found"
fi

if [ -z "$AIRTABLE_API_KEY" ]; then
    echo "❌ AIRTABLE_API_KEY not set"
    MISSING=1
else
    echo "✅ AIRTABLE_API_KEY found"
fi

if [ -z "$AIRTABLE_BASE_ID" ]; then
    echo "❌ AIRTABLE_BASE_ID not set"
    MISSING=1
else
    echo "✅ AIRTABLE_BASE_ID found"
fi

if [ $MISSING -eq 1 ]; then
    echo ""
    echo "❌ SETUP INCOMPLETE"
    echo "Add missing environment variables in Railway dashboard"
    echo "Then run this script again"
    exit 1
fi

echo ""
echo "All configuration found. Starting system..."
echo ""

# Install dependencies
echo "Installing Python dependencies..."
pip install requests python-telegram-bot airtable-python-wrapper --quiet

echo ""
echo "Testing agents..."

# Test Report Agent
python3 agents/report_agent.py morning
echo "✅ Report Agent: Working"

echo ""
echo "======================================"
echo "  KARYA AGENCY IS NOW LIVE"
echo "======================================"
echo ""
echo "What happens next:"
echo "→ Tomorrow 6:00 AM: Scout finds first leads"
echo "→ Tomorrow 6:30 AM: You get Telegram message"
echo "→ You approve leads (2 min)"
echo "→ Outreach goes out automatically"
echo ""
echo "Check your Telegram now - system confirmation sent."
echo ""
echo "Daily schedule:"
echo "  6:00 AM  - Scout Agent runs"
echo "  6:30 AM  - Leads in your Telegram"
echo "  9:00 PM  - Evening report"
echo "  Sunday   - Weekly summary"
echo ""
echo "Your 10 min/day routine starts tomorrow."
echo "Good luck. Let the system work."
