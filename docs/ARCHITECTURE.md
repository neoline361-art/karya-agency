# Architecture

Karya Agency uses three autonomous AI agents orchestrated via cron/scheduling:

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│ Scout Agent │────>│ Delivery     │────>│ Report Agent│
│ (lead gen)  │     │ Agent        │     │ (reporting) │
└─────────────┘     │ (build/deliv)│     └─────────────┘
                    └──────────────┘
```

## Agent Design

Each agent is self-contained with its own config and can run independently.

| Agent | Trigger | Output |
|-------|---------|--------|
| Scout | Cron (6 AM daily) | Telegram: 3-5 curated leads |
| Delivery | On payment webhook | WhatsApp bot files, setup guide |
| Report | Cron (6 AM, 9 PM, Sun) | Telegram: daily/weekly summary |

## Stack

- Python 3.11+ with httpx (async HTTP)
- Gemini AI for lead research and client communication
- Telegram Bot API for human-in-the-loop approvals
- n8n workflows for automation orchestration
- Razorpay for payment processing
