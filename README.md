<div align="center">
  <h1>Karya Agency</h1>
  <p><strong>AI Automation for Karnataka Businesses</strong></p>
  <p>WhatsApp chatbots · Lead capture · Business automation — built and delivered by AI agents.</p>
  <p>
    <a href="https://github.com/neoline361-art/karya-agency/actions"><img src="https://img.shields.io/github/actions/workflow/status/neoline361-art/karya-agency/ci.yml?branch=main&logo=github&label=CI" alt="CI"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache%202.0-blue" alt="License"></a>
    <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.11%2B-blue?logo=python" alt="Python 3.11+"></a>
    <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-blueviolet" alt="PRs welcome"></a>
    <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/Changelog-v1.0-blue" alt="Changelog"></a>
    <a href="SECURITY.md"><img src="https://img.shields.io/badge/Security-Policy-blue" alt="Security"></a>
  </p>
</div>

---

An AI-powered automation agency system. Three AI agents handle the full cycle — finding clients, building products, and reporting results.

## System Overview

```
SCOUT AGENT → Finds leads → Sends to Telegram for approval
DELIVERY AGENT → Builds product → Delivers → Collects payment
REPORT AGENT → Daily summary every morning and evening
```

## Agents

| Agent | File | Schedule | What It Does |
|-------|------|----------|-------------|
| **Scout** | `agents/scout_agent.py` | 6 AM daily | Searches for leads via Gemini AI, generates outreach, sends to Telegram |
| **Delivery** | `agents/delivery_agent.py` | On payment | Customizes WhatsApp chatbot, creates Razorpay links, setup docs |
| **Report** | `agents/report_agent.py` | 6 AM / 9 PM / Sun | Morning briefing, evening summary, weekly report via Telegram |

## Services

| Service | Price | Delivery |
|---------|-------|----------|
| WhatsApp Chatbot | ₹3,999 | 3 days |
| Lead Capture System | ₹5,999 | 5 days |
| Business Automation | ₹7,999 | 7 days |
| Monthly Maintenance | ₹999/mo | Ongoing |

## Quick Start

```bash
git clone https://github.com/neoline361-art/karya-agency.git
cd karya-agency
pip install -e ".[dev]"

# Set environment (see .env.example)
export GEMINI_API_KEY="your_key"
export TELEGRAM_BOT_TOKEN="your_token"
export AIRTABLE_API_KEY="your_key"

# Run a scout cycle
python3 -m agents.scout_agent

# Send test report
python3 -m agents.report_agent morning
```

## Documentation

| Resource | Description |
|----------|-------------|
| [Architecture](docs/ARCHITECTURE.md) | Agent design and system overview |
| [Setup Guide](docs/SETUP.md) | Complete setup walkthrough |
| [Daily Ops](docs/DAILY_OPS.md) | 10-minute daily routine |
| [Troubleshooting](docs/TROUBLESHOOT.md) | Error resolution guide |

## Project Structure

```
karya-agency/
├── agents/              # AI agents
│   ├── config.py        # Shared configuration
│   ├── scout_agent.py   # Lead generation
│   ├── delivery_agent.py# Product delivery
│   └── report_agent.py  # Daily reporting
├── templates/           # Client templates
├── workflows/           # n8n workflows
├── website/             # GitHub Pages landing page
├── docs/                # Documentation
├── scripts/             # Deployment scripts
├── assets/              # Images and screenshots
├── .github/             # CI, issue templates
└── pyproject.toml       # Python packaging
```

## License

Apache 2.0 — see [LICENSE](LICENSE).

---

<div align="center">
  <sub>Ramanagara, Karnataka · neoline361@gmail.com</sub>
</div>
