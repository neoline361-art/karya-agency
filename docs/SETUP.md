# COMPLETE SETUP GUIDE
## Do steps in exact order. Never skip.

---

## ACCOUNTS TO CREATE (Week 1)
### All free. All with your dedicated Gmail.

---

### ACCOUNT 1: GitHub
**URL:** https://github.com/signup
**Use:** neoline361@gmail.com (or your dedicated Gmail)
**Why:** Hosts your code and website for free

Steps:
1. Go to github.com/signup
2. Enter your dedicated Gmail
3. Create username: karya-agency (or similar)
4. Verify email
5. Done

---

### ACCOUNT 2: Railway
**URL:** https://railway.app
**Use:** Login with GitHub (click "Login with GitHub")
**Why:** Free cloud server that runs your agents 24/7

Steps:
1. Go to railway.app
2. Click "Login with GitHub"
3. Authorize Railway
4. Done - no extra signup needed

---

### ACCOUNT 3: Airtable
**URL:** https://airtable.com/signup
**Use:** Your dedicated Gmail
**Why:** Free database to track clients, revenue, leads

Steps:
1. Go to airtable.com/signup
2. Enter Gmail
3. Choose "Just me" for team size
4. Choose "Sales CRM" template (we will modify it)
5. Done

---

### ACCOUNT 4: Razorpay
**URL:** https://dashboard.razorpay.com/signup
**Use:** Your dedicated Gmail + phone 6363759206
**Why:** Receives payments from clients to your bank account
**Important:** This is where real money comes in

Steps:
1. Go to dashboard.razorpay.com/signup
2. Enter Gmail and phone
3. Verify OTP on 6363759206
4. Complete KYC (need Aadhaar + PAN - ask parent/guardian if needed)
5. Add bank account where money should go
6. Done

NOTE: Razorpay KYC needs either your PAN or parent's. This is mandatory for receiving money legally.

---

### ACCOUNT 5: Google AI Studio (Gemini API)
**URL:** https://aistudio.google.com
**Use:** Your dedicated Gmail
**Why:** Free AI that powers your agents (1500 requests/day free)

Steps:
1. Go to aistudio.google.com
2. Login with dedicated Gmail
3. Click "Get API Key"
4. Click "Create API Key"
5. COPY THIS KEY - save it in a text file on your phone
6. Done

---

### ACCOUNT 6: n8n Cloud
**URL:** https://app.n8n.cloud/register
**Use:** Your dedicated Gmail
**Why:** Free automation engine that connects everything

Steps:
1. Go to app.n8n.cloud/register
2. Enter Gmail
3. Free tier gives you 5,000 executions/month
4. Done

---

### ACCOUNT 7: LinkedIn
**URL:** https://linkedin.com/signup
**Use:** Your real name + dedicated Gmail
**Why:** This is where clients come from

Profile setup (important):
- Name: [Your Real Name]
- Headline: "AI Automation Developer | Building WhatsApp Chatbots for Karnataka Businesses"
- Location: Ramanagara, Karnataka
- Profile photo: Clear face photo, good lighting
- About section: Copy from templates/linkedin_about.txt

---

## TELEGRAM BOT SETUP

You said you have 2 Telegram bots from BotFather. Good.

You need 2 bots:
1. **KARYA_ALERTS_BOT** - sends you daily reports and alerts
2. **KARYA_APPROVE_BOT** - sends you messages to approve/reject

For each bot, get the token from BotFather:
1. Open Telegram
2. Message @BotFather
3. Send /mybots
4. Select your bot
5. Click "API Token"
6. Copy it - save in text file

Also get your personal Chat ID:
1. Message @userinfobot on Telegram
2. It will send your Chat ID
3. Save this number

---

## n8n SETUP (After all accounts created)

### Import Scout Workflow:
1. Open n8n dashboard
2. Click "+" to create new workflow
3. Click three dots menu → "Import from file"
4. Upload `workflows/scout_workflow.json`
5. Configure credentials (Gemini API key, Telegram token)
6. Click "Activate"

### Import Delivery Workflow:
Same steps with `workflows/delivery_workflow.json`

### Import Report Workflow:
Same steps with `workflows/report_workflow.json`

---

## WEBSITE SETUP (GitHub Pages)

1. Go to github.com
2. Create new repository named: `karya-agency.github.io`
3. Make it public
4. Upload files from `website/` folder
5. Go to Settings → Pages → Source: main branch
6. Your website is live at: `karya-agency.github.io`

---

## FINAL CHECKLIST

Before going live, confirm all of these:

- [ ] GitHub account created
- [ ] Railway account created
- [ ] Airtable account created
- [ ] Razorpay account created + KYC done
- [ ] Gemini API key saved
- [ ] n8n account created
- [ ] LinkedIn profile complete
- [ ] Telegram bot tokens saved
- [ ] Your Telegram Chat ID saved
- [ ] All 3 n8n workflows imported and active
- [ ] Website live on GitHub Pages

When all boxes checked → system is live → agents start working next morning 6 AM.
