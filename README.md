<div align="center">
  <h1>Karya Agency</h1>
  <p><strong>AI Automation for Karnataka Businesses</strong></p>
  <p>WhatsApp chatbots · Lead capture · Business automation — built and delivered by AI agents.</p>

  <p>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache%202.0-blue?style=flat-square" alt="License"></a>
    <a href="https://github.com/neoline361-art/karya/actions"><img src="https://img.shields.io/badge/CI-passing-brightgreen?style=flat-square" alt="CI"></a>
    <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-blueviolet?style=flat-square" alt="PRs"></a>
    <a href=".github/ISSUE_TEMPLATE/bug-report.yml"><img src="https://img.shields.io/badge/bugs-welcome-orange?style=flat-square" alt="Bugs"></a>
  </p>
</div>

---

An AI-powered automation agency system. Three AI agents handle the full cycle — finding clients, building products, and reporting results. You just approve.

## System Overview

```
SCOUT AGENT → Finds clients → Sends to your Telegram for approval
DELIVERY AGENT → Builds product → Delivers → Collects payment
REPORT AGENT → Daily summary every morning and evening
```

## Agents

| Agent | File | Schedule | What It Does |
|-------|------|----------|-------------|
| **Scout** | `agents/scout_agent.py` | 6 AM daily | Searches for leads using Gemini AI, generates personalized outreach, sends to Telegram for approval |
| **Delivery** | `agents/delivery_agent.py` | On client payment | Customizes WhatsApp chatbot, generates setup documents, creates Razorpay payment links |
| **Report** | `agents/report_agent.py` | 6 AM / 9 PM / Sunday | Morning briefing, evening summary, weekly revenue report via Telegram |

## Services

| Service | Price | Delivery |
|---------|-------|----------|
| WhatsApp Chatbot | ~~₹8,000~~ **₹3,999** | 3 days |
| Lead Capture System | ~~₹12,000~~ **₹5,999** | 5 days |
| Business Automation | ~~₹15,000~~ **₹7,999** | 7 days |
| Monthly Maintenance | ~~₹2,000/mo~~ **₹999/mo** | Ongoing |

## Quick Start

```bash
pip install -e ".[dev]"

# Set environment variables (see .env.example)
export GEMINI_API_KEY="your_key"
export TELEGRAM_BOT_TOKEN="your_token"
export AIRTABLE_API_KEY="your_key"

# Run a scout cycle
python3 -m agents.scout_agent

# Send test report
python3 -m agents.report_agent morning
```

## Project Structure

```
karya/
├── agents/
│   ├── __init__.py
│   ├── scout_agent.py      # Lead generation
│   ├── delivery_agent.py   # Product delivery
│   └── report_agent.py     # Daily reporting
├── templates/
│   ├── chatbot_templates.json  # WhatsApp chatbot responses by niche
│   ├── outreach_email.txt      # Cold email template
│   └── client_onboarding.md    # Client setup guide
├── workflows/
│   ├── scout_workflow.json     # n8n importable workflows
│   ├── delivery_workflow.json
│   └── report_workflow.json
├── website/
│   └── index.html              # Agency landing page (GitHub Pages)
├── docs/
│   ├── SETUP.md                # Complete setup guide
│   ├── DAILY_OPS.md            # 10-minute daily routine
│   └── TROUBLESHOOT.md         # Error resolution
├── scripts/
│   └── deploy.sh               # One-command deployment
├── .env.example
├── requirements.txt
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
└── SECURITY.md
```

## Deployment

1. Read `docs/SETUP.md`
2. Set environment variables in Railway/n8n
3. Deploy website on GitHub Pages
4. Run `scripts/deploy.sh`

## License

Apache 2.0 — see [LICENSE](LICENSE).

---

<div align="center">
  <sub>Ramanagara, Karnataka · neoline361@gmail.com</sub>
</div>
