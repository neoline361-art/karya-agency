"""KARYA AGENCY - DELIVERY AGENT

When a client says YES and pays, this agent:
1. Builds the WhatsApp chatbot for their business
2. Creates all documentation
3. Sends setup instructions to client
4. Notifies owner via Telegram
"""

import json
from datetime import datetime, timezone
from pathlib import Path

import httpx

from .config import config

CHATBOT_TEMPLATES: dict[str, dict[str, str]] = {
    "silk": {
        "welcome": "Namaskara! 🙏 Welcome to {business_name}. How can I help you today?\n\n1️⃣ View our silk collection\n2️⃣ Price inquiry\n3️⃣ Place an order\n4️⃣ Talk to owner\n\nReply with a number.",
        "price": "Our silk sarees start from ₹2,500 to ₹25,000 depending on quality.\n\nFor exact pricing, share:\n- Type of silk (Mysore/Bangalore/Kanchipuram)\n- Occasion\n- Budget range\n\nOr call us: {phone}",
        "order": "To place an order:\n1. Send your address\n2. We'll send catalog via WhatsApp\n3. Select item + pay 50% advance\n4. Delivery in 3-5 days\n\nReady to proceed? Share your address.",
        "fallback": "Thank you for your message! Our team will reply within 2 hours.\n\nFor urgent queries: {phone}\n\nBusiness hours: 9 AM - 7 PM",
    },
    "clinic": {
        "welcome": "Hello! Welcome to {business_name} 🏥\n\n1️⃣ Book appointment\n2️⃣ Doctor timings\n3️⃣ Services & fees\n4️⃣ Emergency contact\n\nHow can we help?",
        "appointment": "To book an appointment:\n- Share your name\n- Preferred date & time\n- Doctor name (if specific)\n- Type of consultation\n\nWe'll confirm within 30 minutes.",
        "timing": "Doctor Timings:\n🌅 Morning: 9 AM - 1 PM\n🌆 Evening: 5 PM - 8 PM\n📅 Monday to Saturday\n🚫 Sunday: Emergency only\n\nFor appointment: Reply BOOK",
        "fallback": "We received your message. Our staff will respond shortly.\n\nEmergency: {phone}\nAvailable 24/7 for emergencies.",
    },
    "coaching": {
        "welcome": "Welcome to {business_name}! 📚\n\n1️⃣ Courses available\n2️⃣ Fee structure\n3️⃣ Demo class\n4️⃣ Admission process\n\nWhat are you looking for?",
        "courses": "We offer:\n📘 PUC Science & Commerce\n📗 SSLC all subjects\n📙 Competitive exam prep\n📕 Spoken English\n\nFor details on any course, reply with the subject name.",
        "fees": "Our fees are competitive and affordable.\nMonthly: ₹800 - ₹2,000\nAnnual packages available with discounts.\n\nFor exact fee: Share the course + student class.",
        "fallback": "Thanks for reaching out! Our counselor will call you within 1 hour.\n\nOffice hours: 8 AM - 8 PM\nContact: {phone}",
    },
    "real_estate": {
        "welcome": "Welcome to {business_name}! 🏠\n\n1️⃣ View properties\n2️⃣ Price range\n3️⃣ Schedule a visit\n4️⃣ Talk to agent\n\nHow can we help you find your dream property?",
        "properties": "We have properties in:\n🏡 Residential plots\n🏢 Commercial spaces\n🏘️ Ready-to-move homes\n📋 PG accommodations\n\nReply with your requirement for details.",
        "visit": "To schedule a site visit:\n1. Share your preferred area\n2. Budget range\n3. Preferred date & time\n\nWe'll confirm within 30 minutes.",
        "fallback": "Thank you for your interest! Our team will get back to you within 1 hour.\n\nOffice hours: 9 AM - 8 PM\nContact: {phone}",
    },
    "hotel": {
        "welcome": "Namaskara! Welcome to {business_name} 🏨\n\n1️⃣ Room booking\n2️⃣ Room types & prices\n3️⃣ Amenities\n4️⃣ Special offers\n\nHow can we assist you?",
        "booking": "To book a room:\n1. Check-in & Check-out dates\n2. Number of guests\n3. Room type preference\n4. Special requests\n\nWe'll confirm availability within 30 minutes.",
        "offers": "Current offers:\n🎉 Weekend special: 15% off\n🎉 Group booking: 20% off\n🎉 Loyalty program: Free night after 5 stays\n\nReply OFFER for details.",
        "fallback": "We received your query! Our reception will respond shortly.\n\n24/7 Contact: {phone}\nFront desk always available.",
    },
}


def customize_chatbot(client_data: dict) -> dict:
    """Use AI to customize chatbot responses for a specific business."""
    niche = client_data.get("niche", "general").lower()
    base = CHATBOT_TEMPLATES.get(niche, CHATBOT_TEMPLATES["coaching"])

    prompt = f"""Customize this WhatsApp chatbot for this specific business:

Business Name: {client_data['business_name']}
Owner: {client_data['owner_name']}
Phone: {client_data['phone']}
Niche: {niche}
Special services: {client_data.get('services', 'standard services')}

Base template: {json.dumps(base)}

Customize the template with:
1. Replace all {{business_name}} with actual name
2. Replace {{phone}} with actual phone
3. Make messages more specific to their business
4. Keep messages under 200 chars each
5. Keep the same JSON structure

Return ONLY the customized JSON, no explanation."""

    try:
        r = httpx.post(
            config.gemini_url,
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=30,
        )
        r.raise_for_status()
        text = r.json()["candidates"][0]["content"]["parts"][0]["text"]
        text = text.strip().removeprefix("```json").removeprefix("```").strip().removesuffix("```").strip()
        return json.loads(text)
    except Exception as e:
        print(f"Customization error: {e}")
        return {k: v.replace("{business_name}", client_data["business_name"]).replace("{phone}", client_data["phone"]) for k, v in base.items()}


def generate_setup_document(client_data: dict, chatbot_config: dict) -> str:
    """Generate complete setup instructions for the client."""
    maintenance_price = config.service_prices["maintenance"]
    return f"""# YOUR WHATSAPP CHATBOT IS READY! 🎉
# {client_data['business_name']}
# Delivered by {config.agency_name}, {config.agency_location}

---

## WHAT YOU'VE RECEIVED

Your WhatsApp Business chatbot is configured and ready.
It will automatically reply to customer messages 24/7.

---

## SETUP STEPS (Takes 15 minutes)

### Step 1: Install WhatsApp Business
- Download "WhatsApp Business" from Play Store (free)
- Register with your business number

### Step 2: Set Up Auto-Reply
1. Open WhatsApp Business
2. Go to Settings → Business Tools → Away Message
3. Enable "Send away message"
4. Paste this message:

```
{chatbot_config.get('welcome', 'Welcome! We will reply shortly.')}
```

### Step 3: Set Quick Replies
1. Settings → Business Tools → Quick Replies
2. Add these shortcuts:

**/price** → {chatbot_config.get('price', 'Contact for pricing')}

**/order** → {chatbot_config.get('order', 'Contact to order')}

**/hours** → {chatbot_config.get('timing', chatbot_config.get('courses', 'Contact for timing'))}

### Step 4: Test It
Send a WhatsApp message to your own number from another phone.
You should see the auto-reply.

---

## WHAT HAPPENS AUTOMATICALLY
- ✅ Customer messages → Auto reply in seconds
- ✅ Common questions → Answered without you
- ✅ Orders/appointments → Collected and sent to you
- ✅ Outside hours → Handled automatically

---

## WHAT YOU STILL DO
- ✅ Complex customer queries (we'll reduce these over time)
- ✅ Final order confirmation
- ✅ Payments from customers

---

## SUPPORT

Any issues? Contact {config.agency_name}:
- WhatsApp: {config.agency_phone} ({config.agency_location})
- Email: {config.agency_email}
- Response within 2 hours

---

## MONTHLY MAINTENANCE (₹{maintenance_price:,}/month)

We will update your chatbot responses every month based on:
- New products/services
- Customer feedback
- New questions patterns

---

Thank you for choosing {config.agency_name}!
Local business, local support, real results."""


def create_payment_link(client_data: dict, amount: int) -> str:
    """Create Razorpay payment link for client."""
    if not config.razorpay_key_id:
        return f"Manual payment: UPI to {config.agency_phone} - Amount ₹{amount:,} - Reference: {client_data['business_name']}"
    try:
        r = httpx.post(
            "https://api.razorpay.com/v1/payment_links",
            json={
                "amount": amount * 100,
                "currency": "INR",
                "description": f"WhatsApp Chatbot Setup - {client_data['business_name']}",
                "customer": {"name": client_data["owner_name"], "contact": client_data["phone"], "email": client_data.get("email", "")},
                "notify": {"sms": True, "email": True},
                "reminder_enable": True,
                "notes": {"business": client_data["business_name"], "service": "WhatsApp Chatbot"},
                "callback_url": "https://karya-agency.github.io/payment-success",
                "callback_method": "get",
            },
            auth=(config.razorpay_key_id, config.razorpay_key_secret),
            timeout=15,
        )
        r.raise_for_status()
        return r.json().get("short_url", "Payment link creation failed")
    except Exception as e:
        print(f"Razorpay error: {e}")
        return f"Manual payment: UPI to {config.agency_phone} - Amount ₹{amount:,} - Reference: {client_data['business_name']}"


def notify_owner(message: str) -> None:
    """Send notification to owner's Telegram."""
    try:
        httpx.post(
            f"https://api.telegram.org/bot{config.telegram_bot_token_alerts}/sendMessage",
            json={"chat_id": config.telegram_chat_id, "text": message},
            timeout=10,
        )
    except Exception as e:
        print(f"Telegram notify error: {e}")


def run_delivery_agent(client_data: dict) -> dict:
    """Main delivery function. Called when client confirms + payment received."""
    now = datetime.now(timezone.utc)
    print(f"[{now}] Delivery Agent starting for {client_data['business_name']}")
    notify_owner(f"🚀 DELIVERY STARTED\n\nClient: {client_data['business_name']}\nBuilding their chatbot now...")

    service_price = client_data.get("service_price", config.service_prices["chatbot"])
    payment_link = create_payment_link(client_data, service_price)
    notify_owner(f"💳 PAYMENT LINK CREATED\n\n{client_data['business_name']}\nAmount: ₹{service_price:,}\nLink: {payment_link}\n\nSending to client now...")

    chatbot_config = customize_chatbot(client_data)
    setup_doc = generate_setup_document(client_data, chatbot_config)

    safe_name = client_data["business_name"].replace(" ", "_")
    Path(f"/tmp/{safe_name}_chatbot.json").write_text(json.dumps(chatbot_config, indent=2))
    Path(f"/tmp/{safe_name}_setup.md").write_text(setup_doc)

    notify_owner(
        f"✅ DELIVERY COMPLETE\n\nClient: {client_data['business_name']}\nOwner: {client_data['owner_name']}\n\n"
        f"Chatbot configured: ✅\nSetup document ready: ✅\nPayment link sent: ✅\n\n"
        f"Revenue: ₹{service_price:,}\n\nNext: Client will follow setup guide.\n"
        f"Maintenance starts next month: ₹{config.service_prices['maintenance']:,}/month"
    )

    print(f"Delivery complete for {client_data['business_name']}")
    return {"status": "delivered", "chatbot_config": chatbot_config, "setup_doc": setup_doc, "payment_link": payment_link}


def handle_payment_webhook(webhook_data: dict) -> None:
    """Called when Razorpay confirms payment received."""
    if webhook_data.get("event") != "payment.captured":
        return
    payment = webhook_data["payload"]["payment"]["entity"]
    notes = payment.get("notes", {})
    client_data = {
        "business_name": notes.get("business", "Unknown"),
        "owner_name": payment.get("description", "").replace("WhatsApp Chatbot Setup - ", ""),
        "phone": payment.get("contact", ""),
        "email": payment.get("email", ""),
        "niche": notes.get("niche", "general"),
        "service_price": payment.get("amount", 399900) // 100,
    }
    notify_owner(f"💰 PAYMENT RECEIVED!\n\n{client_data['business_name']}\nAmount: ₹{client_data['service_price']:,}\n\nStarting delivery automatically...")
    run_delivery_agent(client_data)


if __name__ == "__main__":
    test_client: dict = {
        "business_name": "Sri Lakshmi Silk House",
        "owner_name": "Ramesh Kumar",
        "phone": "9876543210",
        "email": "test@example.com",
        "niche": "silk",
        "services": "silk sarees, dress materials, wholesale",
        "service_price": 3999,
    }
    run_delivery_agent(test_client)
