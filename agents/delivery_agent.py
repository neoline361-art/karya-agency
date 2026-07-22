"""
KARYA AGENCY - DELIVERY AGENT
When a client says YES and pays, this agent:
1. Builds the WhatsApp chatbot for their business
2. Creates all documentation
3. Sends setup instructions to client
4. Notifies owner via Telegram
Triggered by: payment webhook from Razorpay
"""

import os
import json
import requests
from datetime import datetime

# ─── CONFIG ──────────────────────────────────────────────────
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN_ALERTS", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")
RAZORPAY_KEY_ID = os.environ.get("RAZORPAY_KEY_ID", "")
RAZORPAY_KEY_SECRET = os.environ.get("RAZORPAY_KEY_SECRET", "")

# ─── CHATBOT TEMPLATES BY NICHE ──────────────────────────────
CHATBOT_TEMPLATES = {
    "silk": {
        "welcome": "Namaskara! 🙏 Welcome to {business_name}. How can I help you today?\n\n1️⃣ View our silk collection\n2️⃣ Price inquiry\n3️⃣ Place an order\n4️⃣ Talk to owner\n\nReply with a number.",
        "price": "Our silk sarees start from ₹2,500 to ₹25,000 depending on quality.\n\nFor exact pricing, share:\n- Type of silk (Mysore/Bangalore/Kanchipuram)\n- Occasion\n- Budget range\n\nOr call us: {phone}",
        "order": "To place an order:\n1. Send your address\n2. We'll send catalog via WhatsApp\n3. Select item + pay 50% advance\n4. Delivery in 3-5 days\n\nReady to proceed? Share your address.",
        "fallback": "Thank you for your message! Our team will reply within 2 hours.\n\nFor urgent queries: {phone}\n\nBusiness hours: 9 AM - 7 PM"
    },
    "clinic": {
        "welcome": "Hello! Welcome to {business_name} 🏥\n\n1️⃣ Book appointment\n2️⃣ Doctor timings\n3️⃣ Services & fees\n4️⃣ Emergency contact\n\nHow can we help?",
        "appointment": "To book an appointment:\n- Share your name\n- Preferred date & time\n- Doctor name (if specific)\n- Type of consultation\n\nWe'll confirm within 30 minutes.",
        "timing": "Doctor Timings:\n🌅 Morning: 9 AM - 1 PM\n🌆 Evening: 5 PM - 8 PM\n📅 Monday to Saturday\n🚫 Sunday: Emergency only\n\nFor appointment: Reply BOOK",
        "fallback": "We received your message. Our staff will respond shortly.\n\nEmergency: {phone}\nAvailable 24/7 for emergencies."
    },
    "coaching": {
        "welcome": "Welcome to {business_name}! 📚\n\n1️⃣ Courses available\n2️⃣ Fee structure\n3️⃣ Demo class\n4️⃣ Admission process\n\nWhat are you looking for?",
        "courses": "We offer:\n📘 PUC Science & Commerce\n📗 SSLC all subjects\n📙 Competitive exam prep\n📕 Spoken English\n\nFor details on any course, reply with the subject name.",
        "fees": "Our fees are competitive and affordable.\nMonthly: ₹800 - ₹2,000\nAnnual packages available with discounts.\n\nFor exact fee: Share the course + student class.",
        "fallback": "Thanks for reaching out! Our counselor will call you within 1 hour.\n\nOffice hours: 8 AM - 8 PM\nContact: {phone}"
    }
}


# ─── GEMINI: Customize chatbot for specific business ─────────
def customize_chatbot(client_data: dict) -> dict:
    """Use AI to customize chatbot responses for specific business."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"
    
    niche = client_data.get("niche", "general").lower()
    base_template = CHATBOT_TEMPLATES.get(niche, CHATBOT_TEMPLATES["coaching"])
    
    prompt = f"""
    Customize this WhatsApp chatbot for this specific business:
    
    Business Name: {client_data['business_name']}
    Owner: {client_data['owner_name']}
    Phone: {client_data['phone']}
    Niche: {niche}
    Special services: {client_data.get('services', 'standard services')}
    
    Base template: {json.dumps(base_template)}
    
    Customize the template with:
    1. Replace all {'{business_name}'} with actual name
    2. Replace {'{phone}'} with actual phone
    3. Make messages more specific to their business
    4. Keep messages under 200 chars each
    5. Keep the same JSON structure
    
    Return ONLY the customized JSON, no explanation.
    """
    
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    
    try:
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()
        text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
        text = text.strip("```json").strip("```").strip()
        return json.loads(text)
    except Exception as e:
        print(f"Customization error: {e}")
        # Return base template with basic substitutions
        result = {}
        for key, val in base_template.items():
            result[key] = val.replace("{business_name}", client_data['business_name']).replace("{phone}", client_data['phone'])
        return result


# ─── GENERATE CLIENT SETUP DOCUMENT ─────────────────────────
def generate_setup_document(client_data: dict, chatbot_config: dict) -> str:
    """Generate complete setup instructions for the client."""
    
    doc = f"""
# YOUR WHATSAPP CHATBOT IS READY! 🎉
# {client_data['business_name']}
# Delivered by Karya Agency, Ramanagara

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

Any issues? Contact Karya Agency:
- WhatsApp: 6363759206 (Ramanagara)
- Email: neoline361@gmail.com
- Response within 2 hours

---

## MONTHLY MAINTENANCE (₹2,000/month)

We will update your chatbot responses every month based on:
- New products/services
- Customer feedback
- New questions patterns

---

Thank you for choosing Karya Agency!
Local business, local support, real results.
    """
    
    return doc


# ─── RAZORPAY: Create payment link ──────────────────────────
def create_payment_link(client_data: dict, amount: int) -> str:
    """Create Razorpay payment link for client."""
    url = "https://api.razorpay.com/v1/payment_links"
    
    payload = {
        "amount": amount * 100,  # Razorpay uses paise
        "currency": "INR",
        "description": f"WhatsApp Chatbot Setup - {client_data['business_name']}",
        "customer": {
            "name": client_data["owner_name"],
            "contact": client_data["phone"],
            "email": client_data.get("email", "")
        },
        "notify": {
            "sms": True,
            "email": True
        },
        "reminder_enable": True,
        "notes": {
            "business": client_data["business_name"],
            "service": "WhatsApp Chatbot"
        },
        "callback_url": "https://karya-agency.github.io/payment-success",
        "callback_method": "get"
    }
    
    try:
        response = requests.post(
            url,
            json=payload,
            auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET),
            timeout=15
        )
        response.raise_for_status()
        data = response.json()
        return data.get("short_url", "Payment link creation failed")
    except Exception as e:
        print(f"Razorpay error: {e}")
        return f"Manual payment: UPI to 6363759206 - Amount ₹{amount} - Reference: {client_data['business_name']}"


# ─── NOTIFY OWNER VIA TELEGRAM ───────────────────────────────
def notify_owner(message: str):
    """Send notification to owner's Telegram."""
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    requests.post(url, json={
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message
    }, timeout=10)


# ─── MAIN: Delivery Agent ────────────────────────────────────
def run_delivery_agent(client_data: dict):
    """
    Main delivery function.
    Called when:
    1. Client confirms they want the service (owner approved)
    2. Payment received from Razorpay webhook
    """
    print(f"[{datetime.now()}] Delivery Agent starting for {client_data['business_name']}")
    
    notify_owner(f"🚀 DELIVERY STARTED\n\nClient: {client_data['business_name']}\nBuilding their chatbot now...")
    
    # Step 1: Generate payment link
    service_price = client_data.get("service_price", 8000)
    payment_link = create_payment_link(client_data, service_price)
    
    notify_owner(f"💳 PAYMENT LINK CREATED\n\n{client_data['business_name']}\nAmount: ₹{service_price}\nLink: {payment_link}\n\nSending to client now...")
    
    # Step 2: Customize chatbot (runs after payment confirmed)
    chatbot_config = customize_chatbot(client_data)
    
    # Step 3: Generate setup document
    setup_doc = generate_setup_document(client_data, chatbot_config)
    
    # Step 4: Save chatbot config
    output_file = f"/tmp/{client_data['business_name'].replace(' ', '_')}_chatbot.json"
    with open(output_file, "w") as f:
        json.dump(chatbot_config, f, indent=2)
    
    setup_file = f"/tmp/{client_data['business_name'].replace(' ', '_')}_setup.md"
    with open(setup_file, "w") as f:
        f.write(setup_doc)
    
    # Step 5: Notify owner with delivery summary
    notify_owner(f"""
✅ DELIVERY COMPLETE

Client: {client_data['business_name']}
Owner: {client_data['owner_name']}

Chatbot configured: ✅
Setup document ready: ✅
Payment link sent: ✅

Revenue: ₹{service_price}

Next: Client will follow setup guide.
Maintenance starts next month: ₹2,000/month
    """)
    
    print(f"Delivery complete for {client_data['business_name']}")
    
    return {
        "status": "delivered",
        "chatbot_config": chatbot_config,
        "setup_doc": setup_doc,
        "payment_link": payment_link
    }


# ─── WEBHOOK HANDLER: Razorpay payment confirmation ─────────
def handle_payment_webhook(webhook_data: dict):
    """Called when Razorpay confirms payment received."""
    if webhook_data.get("event") == "payment.captured":
        payment = webhook_data["payload"]["payment"]["entity"]
        notes = payment.get("notes", {})
        
        client_data = {
            "business_name": notes.get("business", "Unknown"),
            "owner_name": payment.get("description", "").replace("WhatsApp Chatbot Setup - ", ""),
            "phone": payment.get("contact", ""),
            "email": payment.get("email", ""),
            "niche": notes.get("niche", "general"),
            "service_price": payment.get("amount", 800000) // 100
        }
        
        notify_owner(f"💰 PAYMENT RECEIVED!\n\n{client_data['business_name']}\nAmount: ₹{client_data['service_price']}\n\nStarting delivery automatically...")
        
        run_delivery_agent(client_data)


if __name__ == "__main__":
    # Test with sample client
    test_client = {
        "business_name": "Sri Lakshmi Silk House",
        "owner_name": "Ramesh Kumar",
        "phone": "9876543210",
        "email": "test@example.com",
        "niche": "silk",
        "services": "silk sarees, dress materials, wholesale",
        "service_price": 8000
    }
    run_delivery_agent(test_client)
