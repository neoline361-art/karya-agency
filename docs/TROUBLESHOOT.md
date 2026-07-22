# TROUBLESHOOT GUIDE
## Something broke? Fix it here.

---

## PROBLEM 1: Not getting Telegram messages

**Check:**
1. Is n8n workflow active? → Go to n8n dashboard → check green toggle on workflow
2. Is Telegram bot token correct? → Go to Railway → Environment variables → check TELEGRAM_BOT_TOKEN
3. Did you message your bot once? → Open Telegram → find your bot → send /start

**Fix:**
- Restart n8n workflow (toggle off, toggle on)
- If still broken → check Railway logs for error message

---

## PROBLEM 2: Gemini API errors

**Symptom:** No leads found, error in logs

**Check:**
- Free tier limit: 1,500 requests/day
- If you hit limit, wait until midnight (Indian time)

**Fix:**
- Reduce niches searched per day (edit scout_agent.py line: `random.sample(TARGET_NICHES, 3)` → change 3 to 2)

---

## PROBLEM 3: Airtable not saving data

**Check:**
1. Is AIRTABLE_API_KEY correct?
2. Is AIRTABLE_BASE_ID correct?
3. Do tables named "Leads", "Clients", "Logs" exist?

**Fix:**
Create Airtable tables manually:
- Table 1: **Leads** with columns: Business Name, Owner Name, Phone, Email, Problem, Outreach Message, Status, Date Found, Niche
- Table 2: **Clients** with columns: Business Name, Owner Name, Phone, Service, Revenue, Status, Start Date
- Table 3: **Logs** with columns: Event, Time, Status

---

## PROBLEM 4: Razorpay payment link not working

**Check:**
- Is KYC complete on Razorpay? (mandatory)
- Is bank account added and verified?

**Fix:**
- Complete Razorpay KYC fully
- For urgent payment: use UPI manually
  → Ask client: "Pay ₹8,000 to UPI: 6363759206@upi, note: [BusinessName]"

---

## PROBLEM 5: Website not loading

**Check:**
- Did you enable GitHub Pages in repository settings?
- Is repository public?
- Is the file named exactly `index.html`?

**Fix:**
1. Go to GitHub repository
2. Settings → Pages
3. Source: Deploy from branch
4. Branch: main, folder: / (root)
5. Save
6. Wait 5 minutes → check `your-username.github.io/karya-agency`

---

## PROBLEM 6: No clients responding to outreach

**This is normal in Month 1.**

**Why:** Cold outreach takes time. Average response rate is 5-10%.

**What to do:**
- Keep approving leads daily (don't stop)
- Start doing manual outreach too: go to local silk market, introduce yourself
- Join local business WhatsApp groups (ask shopkeepers to add you)

**If still nothing after Month 2:**
→ Change outreach message template in `templates/outreach_email.txt`
→ Ask me (Claude) to write new templates

---

## PROBLEM 7: Client paid but no delivery

**Check:**
- Did Razorpay payment webhook fire?
- Is delivery_agent.py running?

**Immediate fix (manual delivery):**
1. Open `templates/` folder
2. Find template for client's niche
3. Customize manually (takes 30 min)
4. Send to client via WhatsApp
5. Mark as delivered in Airtable

---

## EMERGENCY CONTACTS

**If system completely broken:**
- Ask Claude (claude.ai) for help - explain the error message exactly
- Railway support: railway.app/help
- n8n community: community.n8n.io

**If client is very angry:**
- Refund them via Razorpay
- Better to lose ₹8,000 than reputation
- Fix the issue and use it to improve system
