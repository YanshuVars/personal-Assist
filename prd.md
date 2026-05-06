# MedicFriend — Product Requirements Document
**Your AI-Powered Personal Health Companion**

| Field | Details |
|---|---|
| Document Version | 1.0 — Initial Draft |
| Status | In Progress — Hackathon Build |
| Platform | Web Application |
| Language | English |
| Last Updated | March 2026 |

---

# 1. Executive Summary

> **The One-Line Pitch:** MedicFriend is an AI-powered personal health companion that acts as your family doctor — remembering your complete health history, spotting patterns before they become problems, and walking you into every doctor's appointment fully prepared.

## 1.1 What is MedicFriend?

MedicFriend is a web-based AI health platform built for anyone who wants to take control of their health. Unlike generic symptom checkers or doctor booking platforms, MedicFriend builds a persistent, personalized health memory for every user. Every symptom logged, every lab report uploaded, and every conversation with the AI becomes part of a growing health profile that makes the system smarter and more personalized over time.

The platform combines three core capabilities into one seamless experience: a context-aware AI health chatbot that references your real history, a daily health tracking system that surfaces patterns and trends, and an intelligent bridge to real doctors — finding the right specialist nearby and generating a ready-to-use summary for the appointment.

## 1.2 The Core Problem

Today, when someone feels unwell, they face a broken set of options. They either panic-search symptoms on Google and end up scared by worst-case results, or they dismiss the problem and hope it goes away, or they spend time and money visiting a doctor for something that could have been managed at home. There is no middle layer — no trusted, personalized guide that knows their history and can help them make an informed decision.

Existing solutions are either too generic (symptom checkers with no memory), too transactional (doctor booking apps with no intelligence), or too expensive and hardware-locked (premium wellness apps tied to wearables). MedicFriend fills this gap by combining persistent AI memory with actionable real-world guidance — completely accessible on the web, for free, for everyone.

## 1.3 Why Now?

Large language models have reached a capability level where genuinely useful, safe, and contextual medical guidance is possible at low cost. RAG (Retrieval Augmented Generation) technology now allows AI systems to reference personalized user history rather than giving generic responses. Combined with India's growing digital health awareness, rising smartphone and web penetration, and the persistent doctor-to-patient ratio problem in the country, the timing to build MedicFriend is ideal.

## 1.4 Key Differentiators at a Glance

| Differentiator | What it means | Why it matters |
|---|---|---|
| Longitudinal Memory | AI remembers your full health history across all sessions | Responses feel personal, not generic |
| Doctor Summary PDF | Auto-generates a structured brief for your doctor visit | Saves time, improves care quality |
| Family Profiles | One account manages health for the whole family | True family doctor experience |
| India-First Design | Local doctors, Indian health context baked in | Relevant to 1.4B people |
| End-to-End Journey | From daily logging to doctor visit in one app | No app-switching or data loss |

---

# 2. Problem Statement

## 2.1 The Core Problem in Detail

The average person in India does not have a trusted, personalized health advisor they can consult at any time. The family doctor concept — a doctor who knows your history, your family's history, your lifestyle, and your patterns — is rapidly disappearing in urban areas due to the shift to specialist-heavy healthcare. In rural and tier-2/tier-3 areas, access to any qualified doctor is still severely limited.

This leaves a massive gap: people either over-react (emergency room visits for manageable conditions), under-react (ignoring early warning signs until they become serious), or make uninformed decisions based on unreliable internet searches. None of these outcomes are good for the patient or the healthcare system.

## 2.2 Specific Pain Points

- **Zero Health Continuity:** No memory across health interactions — every doctor visit starts from scratch. Patients repeat their history repeatedly and important patterns get missed.
- **Generic Advice:** Symptom checkers like Google give the same answer to everyone regardless of personal history, age, existing conditions, or medication.
- **Wrong Escalation Decisions:** Without a trusted first layer of guidance, patients either rush to specialists unnecessarily or delay care that is genuinely needed.
- **Unproductive Doctor Visits:** Patients walk into doctor appointments unprepared. Doctors spend the first 5–10 minutes gathering history that could have been provided in a structured brief.
- **Family Health Management Gap:** Managing health for elderly parents or young children while living separately is logistically difficult. There is no single place to track a family's health collectively.
- **Health Literacy Barrier:** Even when patients receive lab reports or prescriptions, most cannot interpret them without medical training. There is no accessible plain-language explanation layer.

## 2.3 The Gap in Existing Solutions

| Existing Solution | What it does | What it misses |
|---|---|---|
| Google / WebMD | Symptom info lookup | No memory, no personalization, causes panic |
| Practo / MediBuddy | Doctor booking | No AI layer, no health memory, transactional only |
| Ada Health | Symptom checker chatbot | No persistent memory, not India-specific |
| Oura / Apple Health | Health tracking | Hardware dependent, no AI guidance layer |
| August AI | AI health companion | Not India-focused, no family profiles, no local doctors |

> **The Whitespace MedicFriend Occupies:** No existing product combines persistent AI health memory + personalized guidance + family profile management + India-specific doctor discovery + doctor visit preparation in a single, free, web-accessible platform. That is the exact gap MedicFriend is built to fill.

---

# 3. Target Users & Personas

## 3.1 Primary Target Audience

MedicFriend is built for the general public — any person of any age who wants a trusted, personalized AI health companion. The platform is designed to be accessible to first-time users with no technical background, intuitive enough for elderly users, and powerful enough for health-conscious young professionals who want data-driven insights about their wellbeing.

The common thread across all users is a desire for personalized, trustworthy health guidance that is available on-demand without the friction of booking appointments or the fear of generic, panic-inducing search results.

## 3.2 User Personas

---

### Persona 1 — The Worried Young Professional

**Name:** Arjun Sharma | **Role:** Software Engineer | **Age:** 27

**Pain Points:**
- Experiences recurring headaches and fatigue but dismisses them as work stress
- Googles symptoms at midnight and ends up convinced he has something serious
- Does not visit doctors unless absolutely necessary — too busy, feels it is overreacting
- Has no idea what his last blood test results actually meant

**Goal:** Wants a trusted AI he can check in with quickly that understands his history and tells him honestly whether he needs to worry or not.

---

### Persona 2 — The Caregiving Family Member

**Name:** Priya Mehta | **Role:** Marketing Manager & Daughter | **Age:** 34

**Pain Points:**
- Lives in Bangalore, parents live in Jaipur — tracks their health remotely
- Constantly worried she will miss an early warning sign in her parents' health
- Struggles to keep track of her father's BP medications and her mother's diabetes logs
- Every time her parents visit a doctor it starts from scratch — no history is shared

**Goal:** Wants one place to manage her whole family's health history so she can spot problems early and ensure her parents walk into every doctor visit prepared.

---

### Persona 3 — The Health-Conscious Senior

**Name:** Ramesh Gupta | **Role:** Retired Government Officer | **Age:** 62

**Pain Points:**
- Has hypertension and early-stage diabetes — manages multiple medications daily
- Frequently confused by his own lab reports and cannot remember what his doctor told him 3 months ago
- Wants to understand his health better but finds most apps too complicated
- Lives in a tier-2 city with limited access to specialist doctors

**Goal:** Wants a simple, friendly AI companion that explains things in plain language, reminds him about medications, and helps him find the right specialist when needed.

---

# 4. Goals & Success Metrics

## 4.1 Product Goals

- **Goal 1 — True Personalization:** Build an AI health companion that genuinely feels personalized — referencing real user history in every response, not giving generic answers.
- **Goal 2 — End-to-End Health Journey:** Cover the full health journey in one platform — from daily self-monitoring to home remedy guidance to doctor visit preparation.
- **Goal 3 — Universal Accessibility:** Make the platform accessible and useful to users of all ages and technical backgrounds — from 16 to 65+.
- **Goal 4 — Family Health Coverage:** Build a family health management layer that mirrors the experience of a real family doctor who knows everyone in the household.
- **Goal 5 — Safe AI Behavior:** Ensure the AI is always safe — never diagnosing, always recommending professional consultation for serious symptoms, and escalating emergencies immediately.
- **Goal 6 — India-First Relevance:** Build the India-specific context deeply — local doctor discovery, Indian health patterns, and culturally relevant home remedy suggestions.

## 4.2 Hackathon Demo Goals

> **Primary Demo Goal:** Demonstrate a live chat interaction where MedicFriend references the user's previously logged health history in its AI response — showing the judges that this is a personalized health companion, not just another chatbot. This is the single wow moment the entire demo builds toward.

Secondary demo goals in order of priority:
- Show a Doctor Summary PDF being generated live from stored health history
- Show the nearby doctor finder with specialty filtering on a map
- Show the daily health log form and the resulting health timeline dashboard
- Show a family profile with two members having separate health histories

## 4.3 Success Metrics

| Metric | Target | Why it matters |
|---|---|---|
| AI history references per session | Every chat response cites at least 1 past data point | Validates the core RAG personalization engine |
| Daily health log submissions | User logs health at least 3 days in a row in demo | Proves the daily engagement loop works |
| Doctor summary generation time | PDF generated in under 10 seconds | Shows real-world usability |
| Nearby doctor results | Returns minimum 5 relevant doctors by specialty | Validates Google Maps integration |
| Family profile creation | Second member profile created and isolated correctly | Proves multi-profile architecture works |
| Emergency escalation trigger | Correctly triggers on chest pain or breathing difficulty | Validates safety layer |
| Demo time to wow moment | Judge sees personalized AI response within 90 seconds of demo start | Hackathon judging is fast — hook early |

---

# 5. Scope — In Scope & Out of Scope

> **Scope Philosophy:** Every feature listed as in-scope must be demonstrable end-to-end in the hackathon. If a feature cannot be demoed working, it is out of scope regardless of its value.

## 5.1 In Scope — What MedicFriend Will Build

| Feature | Priority | Description |
|---|---|---|
| AI Health Chatbot with RAG Memory | P0 — Must Have | Personalized AI chat that retrieves and references the user's specific health history in every response |
| Daily Health Log | P0 — Must Have | Form to log symptoms, mood (1–10), sleep hours, water intake, and medications taken daily |
| Health History Ingestion Pipeline | P0 — Must Have | Backend system to convert all user health data into vector embeddings stored in Pinecone |
| User Onboarding & Health Profile | P0 — Must Have | First-time setup collecting age, weight, conditions, medications, family history, allergies |
| Doctor Summary PDF Generator | P0 — Must Have | Auto-generates a structured doctor-ready brief from stored health history — downloadable as PDF |
| Nearby Doctor Finder | P0 — Must Have | Google Maps integration to find doctors by specialty near the user's location |
| Emergency Escalation Layer | P0 — Must Have | AI detects critical symptoms and immediately surfaces emergency contacts and nearest hospital |
| Family Profile Management | P1 — Important | Multiple health profiles under one account — separate RAG memory per family member |
| Lab Report Upload & Explanation | P1 — Important | Upload PDF or image of lab report — AI explains it in plain language |
| Home Remedies & Exercise Suggestions | P1 — Important | Contextual home care recommendations based on current and past health data |
| Health Timeline Dashboard | P1 — Important | Visual weekly/monthly view of logged symptoms, mood trends, and health patterns |
| Medication Reminder & Tracker | P2 — Nice to Have | Log medications and receive reminders — flags missed doses |
| Symptom Trend Alerts | P2 — Nice to Have | Proactive AI notification when a symptom recurs 3+ times in a month |

## 5.2 Out of Scope — What MedicFriend Will NOT Build

- **Medical Diagnosis:** MedicFriend will never provide a medical diagnosis. It guides, suggests, and informs — it does not diagnose.
- **Telemedicine / Video Consultation:** No live video or audio calls between users and doctors. Doctor interaction is limited to the summary PDF and finder feature.
- **Health Insurance Integration:** MedicFriend will not process insurance claims, store insurance data, or integrate with ABHA / Ayushman Bharat in this version.
- **Wearable Device Integration:** No integration with wearables, smartwatches, glucometers, or any hardware devices. All data is manually entered.
- **Payment / Monetization Layer:** No payments, subscription tiers, doctor fee processing, or any financial transactions in this version.
- **Multi-language Support:** The app will be in English only. Hindi and regional language support is deferred to a future version.
- **Prescription Management:** MedicFriend will not store or process prescription data or provide drug dosage advice beyond general information.
- **Native Mobile Application:** No native iOS or Android mobile app in this version. Web-responsive design covers mobile browser access.

> **Note for Vibe Coding:** When prompting your AI coding agent, these out-of-scope items must be explicitly mentioned as exclusions in every relevant prompt. This prevents the agent from building unnecessary complexity, adding payment flows nobody asked for, or creating features that conflict with the medical safety guidelines of the product.

---

*MedicFriend PRD v1.0 | Sections 1–5 of 15 | Hackathon Build*
# MedicFriend — Product Requirements Document
## Sections 6–10

**Product:** MedicFriend — AI-Powered Personal Health Companion
**Version:** 1.0 | **Builder:** Solo Developer + AI Coding Agent
**Platform:** Web Application | **Stack:** Next.js + FastAPI + Supabase + Pinecone + GPT-4o

---

# 6. Feature List with Priority

## 6.1 Priority Framework

| Priority | Label | Definition |
|---|---|---|
| P0 | Must Have | App cannot be demoed without this. Build first, no exceptions. |
| P1 | Important | Significantly strengthens the demo. Build after all P0s are working. |
| P2 | Nice to Have | Deferred to post-hackathon. Mention in pitch as roadmap only. |

---

## 6.2 Complete Feature List

### P0 — Core Demo Features (Non-Negotiable)

---

#### F01 — AI Health Chatbot with RAG Memory
**What it does:** A conversational AI interface that retrieves the user's personal health history from Pinecone before every response, generating answers that feel genuinely personalized rather than generic. Every response consists of two parts — a flowing conversational message followed by a structured action card.

**Structured Card always contains:**
- Home Care recommendations
- Watch For (warning signs)
- See a Doctor If (escalation triggers)
- Contextual action buttons (Find Doctor, Generate Summary)

**Why it's P0:** This is the entire product. The hackathon wow moment lives here. Without this, nothing else matters.

**Acceptance Criteria:**
- AI response must reference at least one piece of the user's stored health history per conversation turn
- Structured card must appear at the bottom of every AI response
- If no health history exists, system prompts user to complete profile before chatting
- Response begins streaming within 2 seconds of message submission
- Conversation history persists across sessions (WhatsApp-style)

---

#### F02 — User Onboarding & Health Profile
**What it does:** A 3-step wizard that collects foundational health data from new users immediately after signup. This data is the seed memory that makes the first chat response personalized even before any daily logs exist.

**Step 1 — Basic Profile:** Name, Age, Gender, Height, Weight, City

**Step 2 — Health Background:** Existing conditions (checkboxes), current medications (free text), known allergies (free text), family history (checkboxes)

**Step 3 — Health Goals:** Why they are here — track daily health, understand reports, manage family health, prepare for doctor visits, general wellness

**Why it's P0:** Without this seed data, the RAG pipeline has nothing to retrieve for new users. The first chat response would be completely generic, killing the personalization story.

**Acceptance Criteria:**
- Wizard must complete in under 3 minutes
- All onboarding data immediately ingested into Pinecone as the user's first health memory vector upon completion
- Profile data also saved to Supabase user_profiles table in structured format
- User cannot access main app until Step 1 is complete (Steps 2 and 3 can be skipped)
- User can return and edit their profile from Settings at any time

---

#### F03 — Daily Health Log
**What it does:** A structured daily form that users fill in once per day to log their current health status. This is the primary ongoing data source that keeps the RAG memory fresh and growing.

**Form Fields:**
- Mood score: slider 1–10 with emoji indicators
- Symptoms today: multi-select chips + free text
- Vitals (optional): BP, blood sugar, weight, temperature
- Sleep hours: slider 0–12
- Water intake: slider in glasses
- Exercise: Yes / Light / No
- Medications taken today: pre-filled from profile, checkboxes

**Why it's P0:** This is what populates the RAG memory over time. Without logs the chatbot has nothing to reference beyond the onboarding profile. Personalization degrades to zero without daily data.

**Acceptance Criteria:**
- Form submission converts all fields into a structured text paragraph and ingests into Pinecone
- Structured version also saved to Supabase health_logs table with timestamp
- If user reports 3 or more concerning symptoms, show inline suggestion to open chat
- User can edit their log within 24 hours of submission
- User cannot submit more than one log per day per profile
- Health streak counter increments on dashboard after each submission

---

#### F04 — Health History Ingestion Pipeline
**What it does:** The invisible backend system that converts every piece of user health data — onboarding profile, daily logs, chat conversations, uploaded reports — into vector embeddings and stores them in Pinecone with proper metadata tagging.

**Data types ingested:**
- `onboarding_profile` — from F02
- `daily_log` — from F03
- `conversation` — after every chat session
- `lab_report` — from F09
- `doctor_summary` — after every PDF generation

**Why it's P0:** This is the technical backbone of the entire product. Every other feature either feeds into this pipeline or reads from it. Without it, RAG does not work and MedicFriend is just a generic chatbot.

**Acceptance Criteria:**
- Every data ingestion must tag vectors with: `user_id`, `profile_id` (for family members), `data_type`, `timestamp`
- Pinecone query must always filter by both `user_id` AND `profile_id` to ensure complete data isolation
- Chunking strategy: text chunks of 300 words with 50-word overlap
- Embedding model: OpenAI `text-embedding-3-small` (1536 dimensions)
- Ingestion must complete within 3 seconds of data submission
- Failed ingestion must retry once automatically, then log error — never silently discard data

---

#### F05 — Doctor Summary PDF Generator
**What it does:** Automatically generates a structured, doctor-ready health brief by retrieving the user's last 30 days of health history from Pinecone, synthesizing it with GPT-4o, and rendering it as a downloadable PDF. The summary is also stored permanently in the user's profile for future access.

**PDF Contains:**
- Patient name, age, gender
- Current complaint (from most recent chat or log)
- Relevant history from last 30 days — symptom patterns, vitals trends, notable entries
- Current medications and allergies
- Family history flags
- Recommended specialist type
- Generated date and MedicFriend branding
- Disclaimer: "This summary was AI-generated and is not a medical diagnosis"

**Two entry points:**
1. "Generate Doctor Summary" button inside the chat structured card (contextual — appears when symptoms are discussed)
2. "Doctor Visit" section in sidebar navigation (always accessible)

**Why it's P0:** This is the second most impressive demo moment after personalized chat. Visually compelling, immediately understandable by judges, and solves a real problem that every person has experienced.

**Acceptance Criteria:**
- PDF generated and available for download within 10 seconds
- Summary must pull from last 30 days of Pinecone data for that user/profile
- Generated PDF also saved to Supabase doctor_summaries table linked to user
- User can access all past generated summaries from "Doctor Visit" history page
- PDF must include disclaimer that it is AI-generated and not a medical diagnosis
- "Find This Type of Doctor" button appears on the summary screen linking to F06 pre-filled with the recommended specialty

---

#### F06 — Emergency Escalation Layer
**What it does:** A safety system that runs a keyword classifier on every user message before the normal RAG flow. If critical emergency keywords are detected, the chat UI immediately shifts to a full-screen emergency alert state, hiding the normal input and showing emergency contacts and nearest hospital options.

**Emergency trigger keywords include:** chest pain, can't breathe, difficulty breathing, severe bleeding, unconscious, stroke, left arm numb, heart attack, suicidal, overdose, seizure

**Emergency UI shows:**
- Red alert banner: "THIS MAY BE AN EMERGENCY"
- Plain language description of why this is serious
- "Call 112 Now" button (India emergency number)
- "Find Nearest Hospital" button (triggers Google Maps with hospitals filter)
- "Show this screen to someone near you" instruction
- "I'm okay, continue normally" dismissal link

**Why it's P0:** Takes 2 hours to build but is critical for a health app. Judges will always ask "what happens if someone describes something serious?" Having a working answer is non-negotiable for credibility.

**Acceptance Criteria:**
- Emergency classifier must run before RAG retrieval on every message — it must never be skipped
- Emergency UI must trigger within 500ms of message submission — faster than normal response
- Normal chat input field must be hidden during emergency state
- Emergency state can only be dismissed by user explicitly clicking "I'm okay, continue normally"
- Emergency events must be logged in Supabase for audit purposes
- System must never attempt to give medical advice during an emergency state — only direct to emergency services

---

### P1 — Important Supporting Features

---

#### F07 — Nearby Doctor Finder
**What it does:** A doctor discovery interface powered by Google Maps Places API that finds relevant doctors near the user's location filtered by specialty. Shown in a split view — list of doctor cards on the left, interactive map on the right.

**Specialty options:** General Physician, Cardiologist, Dermatologist, Neurologist, Orthopedic, ENT, Gynecologist, Pediatrician, Psychiatrist, Other

**Doctor card shows:** Name, specialty, rating, review count, distance, hospital/clinic name, "Get Directions" button

**Two entry points:**
1. "Find a Doctor Nearby" button inside chat structured card
2. "Find Nearby Doctors" in sidebar under "Doctor Visit" section
3. "Find This Type of Doctor" button on Doctor Summary screen — pre-filled with recommended specialty

**Why it's P1:** Google Maps API is plug and play. Completes the end-to-end journey from "I feel sick" to "here is the doctor to visit." One afternoon to build.

**Acceptance Criteria:**
- Specialty field pre-filled from chat context when accessed via chat card button
- Location auto-detected via browser geolocation with manual override option
- Minimum 5 doctor results shown per search
- If no results found nearby, fall back to showing top-rated doctors in the user's city
- Map pins correspond to list cards — clicking either highlights the other
- "Get Directions" opens Google Maps in new tab with directions to that location

---

#### F08 — Family Profile Management
**What it does:** Allows one account owner to create and manage multiple health profiles under a single login — one for themselves and additional ones for family members (parents, children, spouse). Each profile maintains completely separate RAG memory in Pinecone.

**Profile switching:** Dropdown selector always visible at the top of every screen. Switching profiles silently changes all data context — chat history, health logs, dashboard, and RAG retrieval all switch to the selected profile instantly.

**Add member flow:** Same 3-step onboarding wizard as new user. New `profile_id` created in Supabase. Separate namespace in Pinecone using combined `user_id + profile_id` filter.

**Why it's P1:** The "family doctor" metaphor becomes literal here. Especially powerful for the Indian family context. Scoped down to a dropdown + separate RAG context — no separate dashboards per member needed for the hackathon.

**Acceptance Criteria:**
- Maximum 5 profiles per account
- Each profile has completely isolated RAG memory — Pinecone queries always filter by both `user_id` and `profile_id`
- Switching profiles takes under 1 second — no page reload required
- Profile dropdown visible on every authenticated screen
- Deleting a profile must delete all associated Pinecone vectors and Supabase records permanently
- Default profile is always the account owner (cannot be deleted)

---

#### F09 — Lab Report Upload & Explanation
**What it does:** Users can upload a lab report as a PDF or image (JPG/PNG) directly in the chat interface or from the dashboard. GPT-4o vision reads the report and explains every finding in plain, jargon-free language. The explanation appears as a chat response with a structured card. The report is permanently saved to the user's health history and ingested into Pinecone.

**Why it's P1:** GPT-4o vision handles this natively — no complex OCR needed. High impact feature that solves a universal pain point. Fast to build, extremely impressive in a demo.

**Acceptance Criteria:**
- Accepted formats: PDF, JPG, PNG — maximum 10MB per file
- Upload available from chat paperclip icon and Dashboard "Upload Report" button
- AI explanation must be in plain language — every medical term explained
- Explanation follows the same conversational + structured card format as chat responses
- Uploaded report saved to Supabase lab_reports table linked to user and profile
- Report content also ingested into Pinecone with `data_type: lab_report`
- If file format is unsupported or exceeds size limit, show clear error with accepted formats listed

---

#### F10 — Home Remedies & Exercise Suggestions (Baked into Chat)
**What it does:** Not a standalone feature — integrated directly into the chat structured card. When the AI classifies a symptom as non-serious (based on severity scoring in the prompt), the structured card automatically includes a "Home Care" section with relevant home remedies and simple exercises personalized to the user's current condition and health history.

**Why it's P1 but zero extra engineering effort:** The home care section is part of the structured card prompt instructions. No separate endpoint, no separate UI. Just a conditional section in the GPT-4o prompt that activates for non-emergency symptoms.

**Acceptance Criteria:**
- Home Care section appears in structured card for all non-serious symptom responses
- Recommendations must be personalized — reference user's age, existing conditions, and recent logs
- Recommendations must never contradict the user's known allergies or existing medications
- For serious symptoms, Home Care section is replaced by escalation guidance — never both
- Remedies must be practical and accessible — no prescription-only treatments suggested

---

# 7. User Flows

## 7.1 Flow Design Philosophy

MedicFriend follows one golden path: **Log → Chat → Act.** Every screen either feeds data into the system, uses that data to give guidance, or helps the user act on that guidance. The Chat screen is the center of gravity — every other screen either feeds into it or flows out of it.

---

## 7.2 Flow 1 — New User Onboarding

```
TRIGGER: User visits MedicFriend for the first time

[Landing Page]
Hero: "Your AI Family Doctor, Always Available"
CTA: "Get Started Free"
        ↓
[Sign Up Screen]
Email + Password OR Google OAuth
        ↓
Email verified
        ↓
[Onboarding Wizard — 3 Steps with progress bar]

STEP 1 — Basic Profile (required to proceed)
→ Name, Age, Gender, Height, Weight, City
→ [Next →]

STEP 2 — Health Background (skippable)
→ Existing conditions (checkboxes)
→ Current medications (free text)
→ Known allergies (free text)
→ Family history (checkboxes)
→ [Next →] or [Skip for now]

STEP 3 — Health Goals (skippable)
→ What brings you here? (multi-select checkboxes)
→ [Complete Setup] or [Skip for now]
        ↓
[Background: All data ingested into Pinecone + Supabase]
        ↓
[Profile Ready Screen]
"Your health profile is ready, [Name]!"
"MedicFriend now knows your health baseline."
[Start Chatting →]
        ↓
[Dashboard — First Time Empty State]
Friendly prompt: "Log today's health to help
MedicFriend personalize your experience"
[Log Today's Health] ← primary CTA
```

---

## 7.3 Flow 2 — Returning User Daily Loop

```
TRIGGER: Returning user opens app and logs in

[Dashboard]
"Good morning, [Name]"
Last log: [X days ago] / Today ✓
Health streak: [N] days 🔥

Quick Actions:
→ [Log Today's Health]
→ [Chat with MedicFriend]
→ [Upload a Report]
→ [Find a Doctor]
        ↓
User clicks [Log Today's Health]
→ Flow 3 (Daily Health Log)

User clicks [Chat with MedicFriend]
→ Flow 4 (AI Chat)
```

---

## 7.4 Flow 3 — Daily Health Log Submission

```
TRIGGER: User clicks "Log Today's Health"

[Daily Health Log Form]

Section 1 — How are you feeling?
Mood slider: 😞 1 ————— 10 😊

Section 2 — Symptoms today
Multi-select chips: [Headache][Fatigue][Fever]
[Nausea][Body Pain][Cough][Dizziness][None]
+ Free text: "Describe in your own words..."

Section 3 — Vitals (all optional)
Blood Pressure / Blood Sugar / Weight / Temperature

Section 4 — Lifestyle
Sleep hours (slider) / Water intake (slider) / Exercise (Yes/Light/No)

Section 5 — Medications taken today
Pre-filled from profile — checkboxes (taken/missed/N/A)

[Submit Today's Log]
        ↓
[Background processing]
→ Fields formatted into structured text paragraph
→ Text embedded → stored in Pinecone (data_type: daily_log)
→ Structured data saved to Supabase health_logs table
→ Dashboard streak counter updated
        ↓
[Success State]
"Logged! MedicFriend has updated your health memory."

IF 3+ concerning symptoms detected:
→ Inline suggestion appears:
  "You've mentioned headaches 3 times this week.
   Want to chat about this?"
  [Yes, let's chat →] → opens chat with pre-filled context
        ↓
Return to Dashboard
```

---

## 7.5 Flow 4 — AI Chat (Primary Flow)

```
TRIGGER: User opens Chat from sidebar or Dashboard CTA

[Chat Screen]

TOP BAR: [👤 Profile Name ▾] (family switcher dropdown)

Previous conversation history loaded (WhatsApp-style)
Chat input at bottom of screen
[📎 Upload Report] icon beside input

User types: "I've been having headaches for 3 days
and feel tired all the time"
[Send]
        ↓
[BEHIND THE SCENES — invisible to user]
Step 1: Emergency classifier checks message → not emergency → continue
Step 2: Message converted to embedding
Step 3: Pinecone queried with user_id + profile_id filter → top 5 relevant chunks retrieved
  → Retrieved: BP log (elevated, 2 days ago), sleep log (5hrs), onboarding (no known conditions)
Step 4: Prompt built: system role + user profile + retrieved context + current message
Step 5: GPT-4o generates response
        ↓
[AI Response appears in chat]

Conversational message:
"I can see from your recent logs that your sleep has
been around 5 hours the last two nights and your BP
reading on Tuesday was slightly elevated at 138/88.
Persistent headaches combined with fatigue and these
readings could be your body signalling it needs rest
and stress relief. This doesn't seem alarming right
now but worth monitoring closely."

Structured Card:
┌─────────────────────────────────┐
│ 🏠 Home Care                    │
│ • Sleep 7–8 hours tonight       │
│ • Stay hydrated — 8+ glasses    │
│ • 10 min neck and shoulder      │
│   stretch before bed            │
│                                 │
│ 👁 Watch For                    │
│ • BP consistently above 140/90  │
│ • Headache with blurred vision  │
│ • Nausea or vomiting            │
│                                 │
│ 🩺 See a Doctor If              │
│ • Symptoms persist beyond 5 days│
│ • Any of the Watch For signs    │
│   appear                        │
│                                 │
│ [Find a Doctor Nearby →]        │
│ [Generate Doctor Summary →]     │
└─────────────────────────────────┘
        ↓
[Background: conversation saved to Pinecone + Supabase]
```

---

## 7.6 Flow 5 — Emergency Escalation

```
TRIGGER: User types message containing emergency keywords

User types: "I have severe chest pain and my
left arm feels numb"
        ↓
Emergency classifier triggers IMMEDIATELY
(before RAG pipeline runs)
        ↓
[Chat UI transforms to Emergency State]

┌─────────────────────────────────────┐
│ 🚨 THIS MAY BE AN EMERGENCY         │
│                                     │
│ The symptoms you described — chest  │
│ pain with left arm numbness — can   │
│ be signs of a cardiac event.        │
│ Please do not wait.                 │
│                                     │
│ [📞 Call 112 Now]                   │
│ [🏥 Find Nearest Hospital]          │
│                                     │
│ If someone is with you, show them   │
│ this screen immediately.            │
│                                     │
│ ── I'm okay, continue normally ──   │
└─────────────────────────────────────┘

Normal chat input: HIDDEN
Emergency event logged to Supabase
```

---

## 7.7 Flow 6 — Doctor Summary PDF Generation

```
TRIGGER A: User clicks [Generate Doctor Summary] in chat card
TRIGGER B: User navigates to Doctor Visit → Generate Summary

[Summary Generation Screen]
"Generating your Doctor Summary..."
Progress indicator:
→ "Retrieving health history..."
→ "Analysing patterns..."
→ "Formatting summary..."
(3–10 seconds)
        ↓
[PDF Preview shown on screen]

PATIENT HEALTH SUMMARY
Prepared by MedicFriend | [Date]
─────────────────────────────────
Patient: [Name], [Age][Gender]
Current Complaint: [From most recent chat/log]

Relevant History (Last 30 Days):
• [Pattern 1 from RAG retrieval]
• [Pattern 2 from RAG retrieval]
• [Vitals trend if available]

Current Medications: [From profile]
Known Allergies: [From profile]
Family History: [From profile]
Recommended Specialist: [AI suggested]

DISCLAIMER: AI-generated. Not a medical diagnosis.
─────────────────────────────────
[⬇ Download PDF]
[Find This Type of Doctor →] → pre-fills F07 with specialty
        ↓
PDF saved to Supabase doctor_summaries table
Accessible from Doctor Visit history page anytime
```

---

## 7.8 Flow 7 — Nearby Doctor Finder

```
TRIGGER: Via chat card button (pre-filled specialty)
OR sidebar Doctor Visit → Find Nearby Doctors

[Doctor Finder Screen]

Specialty: [General Physician ▾] (pre-filled or manual)
Location: [Auto-detected] or [Type your area]
[Search Doctors]
        ↓
[Split View Results]

LEFT — Doctor Cards:          RIGHT — Google Map
┌──────────────────┐          [Map with pins]
│ Dr. Rajesh Kumar │
│ General Physician│
│ ⭐ 4.6 (124)     │
│ 📍 2.3 km away   │
│ Fortis, Noida    │
│ [Get Directions] │
└──────────────────┘

No results fallback:
→ "No doctors found nearby.
   Showing top-rated in [City] instead."
```

---

## 7.9 Flow 8 — Lab Report Upload

```
TRIGGER: Paperclip icon in chat OR Dashboard "Upload Report"

[File Picker]
Accepted: PDF, JPG, PNG — max 10MB
        ↓
[Processing State]
"Reading your report..."
        ↓
[AI Response in Chat — same format as normal chat]

Conversational explanation in plain language
+ Structured card with what it means and next steps
        ↓
[Background]
→ Report saved to Supabase lab_reports table
→ Report content ingested into Pinecone (data_type: lab_report)
→ Available in health history going forward
```

---

## 7.10 Flow 9 — Family Profile Switching

```
TRIGGER: User clicks profile dropdown at top of any screen

[Profile Dropdown Opens]
┌──────────────────┐
│ 👤 Arjun (You) ✓ │
│ 👴 Papa          │
│ 👵 Mummy         │
│ + Add Member     │
└──────────────────┘

User selects "Papa"
        ↓
[Silent context switch — no page reload]
→ Chat history: Papa's conversations
→ Daily log: logs for Papa
→ RAG: filters by Papa's profile_id
→ Dashboard: Papa's health data
→ Top bar updates: [👴 Papa ▾]

[Add Member] → triggers same 3-step onboarding wizard
→ New profile_id in Supabase
→ Separate Pinecone namespace
→ Returns to app under new member's context
```

---

## 7.11 Complete Navigation Structure

```
SIDEBAR (always visible when authenticated)
├── 🏠  Dashboard
├── 💬  Chat with MedicFriend        ← Primary CTA
├── 📋  Daily Health Log
├── 📂  My Health History
│        └── Past logs (last 30 entries)
│        └── Uploaded reports
├── 🩺  Doctor Visit
│        ├── Generate Summary
│        ├── Past Summaries
│        └── Find Nearby Doctors
├── 👨‍👩‍👧  Family Profiles
└── ⚙️  Settings
         ├── Edit Health Profile
         └── Account & Security
```

---

# 8. Functional Requirements

> **How to read this section:** Each requirement is tagged with a unique ID, the feature it belongs to, and a clear "The system must..." statement. These are the exact acceptance criteria your AI coding agent must satisfy for each feature to be considered complete.

---

## 8.1 Authentication & Onboarding

| ID | Feature | Requirement |
|---|---|---|
| FR-01 | Auth | The system must support email/password signup and Google OAuth via Supabase Auth |
| FR-02 | Auth | The system must prevent access to any authenticated route without a valid session token |
| FR-03 | Auth | The system must redirect unauthenticated users to the login page from any protected route |
| FR-04 | Onboarding | The system must block chat access if Step 1 of onboarding (Basic Profile) is not complete |
| FR-05 | Onboarding | The system must ingest all onboarding data into Pinecone within 3 seconds of wizard completion |
| FR-06 | Onboarding | The system must save onboarding data to Supabase user_profiles table in structured format |
| FR-07 | Onboarding | The system must allow users to return and edit their health profile from Settings at any time |
| FR-08 | Onboarding | The system must allow Steps 2 and 3 of onboarding to be skipped |

---

## 8.2 Daily Health Log

| ID | Feature | Requirement |
|---|---|---|
| FR-09 | Daily Log | The system must prevent more than one log submission per profile per calendar day |
| FR-10 | Daily Log | The system must convert all log fields into a structured text paragraph before ingestion |
| FR-11 | Daily Log | The system must ingest the formatted log text into Pinecone with metadata: user_id, profile_id, data_type: daily_log, timestamp |
| FR-12 | Daily Log | The system must save a structured version of the log to Supabase health_logs table simultaneously |
| FR-13 | Daily Log | The system must allow a user to edit their log within 24 hours of submission |
| FR-14 | Daily Log | The system must update the Pinecone vector and Supabase record when a log is edited — never create a duplicate |
| FR-15 | Daily Log | The system must display an inline chat suggestion if 3 or more concerning symptoms are selected |
| FR-16 | Daily Log | The system must increment the user's health streak counter on the dashboard after each successful submission |

---

## 8.3 AI Chat with RAG Memory

| ID | Feature | Requirement |
|---|---|---|
| FR-17 | Chat | The system must run the emergency keyword classifier on every message before the RAG pipeline |
| FR-18 | Chat | The system must retrieve the top 5 most semantically relevant health history chunks from Pinecone before generating every response |
| FR-19 | Chat | The system must filter all Pinecone queries by both user_id AND profile_id to ensure zero cross-user data leakage |
| FR-20 | Chat | The system must build a combined prompt using: system role definition + user profile from Supabase + retrieved Pinecone context + current message |
| FR-21 | Chat | The system must return every AI response in two parts: conversational message followed by structured action card |
| FR-22 | Chat | The structured card must always contain three sections: Home Care, Watch For, See a Doctor If |
| FR-23 | Chat | The structured card must include contextual action buttons: Find a Doctor and Generate Doctor Summary |
| FR-24 | Chat | The system must save every completed conversation turn to Pinecone with data_type: conversation and to Supabase chat_history table |
| FR-25 | Chat | The system must load and display full conversation history when the user reopens the chat screen |
| FR-26 | Chat | The system must prompt the user to complete their health profile if no Pinecone context exists for their profile |
| FR-27 | Chat | If GPT-4o API fails or times out, the system must show: "Something went wrong, please try again" — the user's message must not be lost |
| FR-28 | Chat | The AI must never use the phrase "you have [condition]" or any equivalent diagnostic statement |
| FR-29 | Chat | The AI must never recommend specific drug names or dosages |
| FR-30 | Chat | The AI must never advise a user to stop or change existing medication |
| FR-31 | Chat | The AI must never guarantee that a symptom is not serious |
| FR-32 | Chat | The AI must always recommend professional consultation for anything beyond mild, clearly non-serious symptoms |
| FR-33 | Chat | The AI must always identify itself as an AI companion, never as a real doctor |
| FR-34 | Chat | The AI must never flag a pattern from fewer than 3 data points |
| FR-35 | Chat | The AI must never use medical jargon without immediately explaining it in plain language |
| FR-36 | Chat | The AI must never provide calorie targets, extreme diet plans, or weight loss advice beyond general healthy eating |

---

## 8.4 Health History Ingestion Pipeline

| ID | Feature | Requirement |
|---|---|---|
| FR-37 | Pipeline | The system must chunk all input text into 300-word segments with 50-word overlap before embedding |
| FR-38 | Pipeline | The system must use OpenAI text-embedding-3-small (1536 dimensions) for all embeddings |
| FR-39 | Pipeline | Every vector stored in Pinecone must include metadata: user_id, profile_id, data_type, timestamp, original_text |
| FR-40 | Pipeline | The system must retry failed ingestion once automatically before logging an error |
| FR-41 | Pipeline | The system must never silently discard data — all ingestion failures must be logged to Supabase error_logs table |
| FR-42 | Pipeline | Ingestion must complete within 3 seconds of data submission for all data types |

---

## 8.5 Doctor Summary PDF

| ID | Feature | Requirement |
|---|---|---|
| FR-43 | PDF | The system must retrieve health data from the last 30 days from Pinecone when generating a summary |
| FR-44 | PDF | The summary must be generated by GPT-4o using a doctor-oriented prompt that structures findings clearly |
| FR-45 | PDF | The PDF must include: patient details, current complaint, relevant 30-day history, medications, allergies, family history, recommended specialist, generation date, MedicFriend branding, AI disclaimer |
| FR-46 | PDF | The PDF must be available for download within 10 seconds of the user triggering generation |
| FR-47 | PDF | Every generated PDF must be saved to Supabase doctor_summaries table linked to user_id and profile_id |
| FR-48 | PDF | The user must be able to access all past generated summaries from the Doctor Visit history page |
| FR-49 | PDF | The summary screen must include a "Find This Type of Doctor" button pre-filled with the recommended specialty |

---

## 8.6 Emergency Escalation

| ID | Feature | Requirement |
|---|---|---|
| FR-50 | Emergency | The system must run the emergency classifier before the RAG pipeline on every single message without exception |
| FR-51 | Emergency | Emergency UI must trigger within 500ms of message submission |
| FR-52 | Emergency | Emergency UI must display: 112 call button, nearest hospital finder, plain language explanation, show-to-someone instruction |
| FR-53 | Emergency | The normal chat input field must be hidden during emergency state |
| FR-54 | Emergency | The system must never attempt to provide medical guidance during emergency state — only direct to emergency services |
| FR-55 | Emergency | Every emergency trigger event must be logged to Supabase emergency_logs table with timestamp and triggering message |
| FR-56 | Emergency | User must explicitly click "I'm okay, continue normally" to dismiss emergency state — it must not auto-dismiss |

---

## 8.7 Nearby Doctor Finder

| ID | Feature | Requirement |
|---|---|---|
| FR-57 | Doctors | The system must request browser geolocation permission on first use of the doctor finder |
| FR-58 | Doctors | The system must accept manual location input if geolocation is denied |
| FR-59 | Doctors | The system must return a minimum of 5 doctor results per search |
| FR-60 | Doctors | If no results found nearby, the system must fall back to top-rated doctors in the user's city |
| FR-61 | Doctors | Each doctor card must display: name, specialty, rating, review count, distance, clinic/hospital name |
| FR-62 | Doctors | "Get Directions" must open Google Maps in a new tab with directions to that location |
| FR-63 | Doctors | Specialty field must be pre-filled when accessed via chat card or Doctor Summary screen |

---

## 8.8 Family Profiles

| ID | Feature | Requirement |
|---|---|---|
| FR-64 | Family | The system must support a maximum of 5 profiles per account |
| FR-65 | Family | Each profile must have a unique profile_id stored in Supabase family_profiles table |
| FR-66 | Family | All Pinecone queries must filter by both user_id AND profile_id at all times |
| FR-67 | Family | Profile switching must complete within 1 second without a page reload |
| FR-68 | Family | Deleting a profile must permanently delete all associated Pinecone vectors and Supabase records |
| FR-69 | Family | The account owner's default profile cannot be deleted |
| FR-70 | Family | Profile dropdown must be visible on every authenticated screen at all times |

---

## 8.9 Lab Report Upload

| ID | Feature | Requirement |
|---|---|---|
| FR-71 | Reports | The system must accept PDF, JPG, and PNG files up to 10MB |
| FR-72 | Reports | Unsupported file types or oversized files must show a clear error message listing accepted formats and size limit |
| FR-73 | Reports | Uploaded files must be processed by GPT-4o vision for plain-language explanation |
| FR-74 | Reports | AI explanation must follow the same conversational + structured card format as regular chat responses |
| FR-75 | Reports | Uploaded report must be saved to Supabase lab_reports table linked to user_id and profile_id |
| FR-76 | Reports | Report content must be ingested into Pinecone with data_type: lab_report for future RAG retrieval |

---

# 9. Non-Functional Requirements

> These define the quality, safety, and reliability standards of MedicFriend. They are not features — they are the standards every feature must meet. Your AI coding agent must apply these as global constraints across the entire codebase.

---

## 9.1 Performance

| ID | Requirement | Standard |
|---|---|---|
| NFR-01 | Chat first token response time | Under 2 seconds from message submission to first character appearing in the UI |
| NFR-02 | Pinecone retrieval time | Under 500ms for a top-5 vector search with metadata filter |
| NFR-03 | Daily log submission to ingestion | Under 3 seconds from form submit to Pinecone ingestion complete |
| NFR-04 | Doctor Summary PDF generation | Under 10 seconds from trigger to downloadable PDF available |
| NFR-05 | Emergency classifier trigger | Under 500ms from message submission — must be faster than normal chat flow |
| NFR-06 | Family profile switching | Under 1 second with no page reload |
| NFR-07 | Page load time | All authenticated pages must load in under 2 seconds on a standard broadband connection |
| NFR-08 | Lab report processing | AI explanation must begin appearing within 5 seconds of file upload completion |

---

## 9.2 Security & Data Isolation

| ID | Requirement | Standard |
|---|---|---|
| NFR-09 | User data isolation | Every Pinecone query must include both user_id AND profile_id filters — no exceptions. Cross-user data access is a critical failure. |
| NFR-10 | Authentication | All API endpoints except /signup and /login must require a valid Supabase JWT token |
| NFR-11 | API key security | All API keys (OpenAI, Pinecone, Google Maps) must be stored as server-side environment variables — never exposed to the frontend or client-side code |
| NFR-12 | Input sanitization | All user text inputs must be sanitized before being used in database queries or AI prompts to prevent injection attacks |
| NFR-13 | HTTPS only | All communication between frontend and backend must use HTTPS — no HTTP in production |
| NFR-14 | Third party data sharing | No user health data must be shared with any third party except OpenAI (for AI processing) and Pinecone (for vector storage) |

---

## 9.3 Reliability & Error Handling

| ID | Requirement | Standard |
|---|---|---|
| NFR-15 | GPT-4o failure | If GPT-4o API fails or times out, display friendly error: "Something went wrong, please try again." User's message must be preserved in the input field. |
| NFR-16 | Pinecone failure | If Pinecone retrieval fails, the system must fall back to generating a response using only the user's Supabase profile — never show a blank screen |
| NFR-17 | Ingestion failure | Failed ingestion must retry once automatically. If retry fails, log to Supabase error_logs. Never silently discard user data. |
| NFR-18 | Empty states | Every screen must have a designed empty state — no blank screens, no unhandled null states anywhere in the app |
| NFR-19 | Form validation | All forms must validate inputs client-side before submission and show clear, human-readable error messages inline |
| NFR-20 | Network offline | If the user loses internet connection, show a clear offline indicator — do not let the app silently hang |

---

## 9.4 AI Safety & Behavior Standards

| ID | Requirement | Standard |
|---|---|---|
| NFR-21 | No diagnosis | The AI must never state "you have [condition]" or any equivalent. Violation of this requirement is a critical failure. |
| NFR-22 | No drug dosages | The AI must never recommend specific drug names or dosages under any circumstances |
| NFR-23 | No medication changes | The AI must never advise a user to stop, reduce, or change their existing medication |
| NFR-24 | No false safety | The AI must never guarantee that a symptom is not serious or tell a user they definitely do not need a doctor |
| NFR-25 | Professional referral | For anything beyond mild, clearly non-serious symptoms, the AI must always recommend professional consultation |
| NFR-26 | AI identity | The AI must always clearly identify itself as an AI companion — never imply it is a real doctor or medical professional |
| NFR-27 | Pattern threshold | The AI must never flag a health pattern from fewer than 3 data points across separate log entries |
| NFR-28 | Plain language | The AI must never use medical jargon without immediately explaining it in plain, accessible language |
| NFR-29 | Mental health | If the AI detects mental health crisis language, it must immediately provide emergency mental health resources alongside its response |
| NFR-30 | Diet advice | The AI must never provide specific calorie targets, extreme diet plans, or aggressive weight loss advice |

---

## 9.5 Usability & Accessibility

| ID | Requirement | Standard |
|---|---|---|
| NFR-31 | Mobile responsive | The entire app must be fully functional on mobile browsers — no horizontal scrolling, no broken layouts below 375px width |
| NFR-32 | Loading states | Every action that takes more than 500ms must show a loading indicator — spinner, skeleton, or progress bar |
| NFR-33 | Accessibility | All interactive elements must have accessible labels. Color alone must never be the only way to convey critical information. |
| NFR-34 | Font readability | Minimum font size of 14px for body text throughout the app — critical for elderly users |
| NFR-35 | Touch targets | All buttons and interactive elements must be minimum 44x44px — critical for mobile and elderly usability |
| NFR-36 | Error messages | All error messages must be in plain English — no technical error codes shown to the user |

---

## 9.6 Scalability (Hackathon Scope)

| ID | Requirement | Standard |
|---|---|---|
| NFR-37 | Concurrent users | Architecture must support at least 50 concurrent users without degradation — sufficient for hackathon demo and judging |
| NFR-38 | Pinecone index capacity | Pinecone index must be configured to handle at least 100,000 vectors — well above hackathon needs, allows room for real users |
| NFR-39 | Stateless backend | FastAPI backend must be stateless — no in-memory session storage. All state lives in Supabase or Pinecone. This enables horizontal scaling later. |

---

# 10. Technical Architecture

## 10.1 Architecture Philosophy

MedicFriend is built as a **lean, solo-developer-friendly architecture** that is production-quality without being over-engineered. Every tool choice prioritizes: fastest path to working demo, minimum configuration overhead, and maximum reliability for a hackathon context. The architecture is stateless on the backend, meaning it can scale horizontally with zero changes when needed post-hackathon.

---

## 10.2 Recommended Tech Stack — Final Decisions

| Layer | Technology | Why This Choice |
|---|---|---|
| Frontend | Next.js 14 (App Router) | Full-stack React, file-based routing, API routes, Vercel native — fastest frontend for solo dev |
| Styling | Tailwind CSS | Utility-first, no context switching, pairs perfectly with Next.js |
| Backend | FastAPI (Python) | Async-native, perfect for AI workloads, minimal boilerplate, OpenAI SDK is Python-native |
| Primary Database | Supabase (PostgreSQL) | Managed Postgres + built-in Auth + real-time + storage — replaces 4 separate tools |
| Vector Database | Pinecone | Managed vector DB, zero infrastructure, simple upsert/query API, free tier sufficient |
| AI — Chat & Reasoning | GPT-4o | Best medical reasoning, function calling, structured output support |
| AI — Embeddings | OpenAI text-embedding-3-small | 1536 dimensions, fast, cheap, matches Pinecone index config |
| AI — Vision (Reports) | GPT-4o Vision | Native PDF and image understanding, no separate OCR needed |
| AI Orchestration | LangChain (Python) | Manages RAG chain, prompt templates, retrieval — prevents prompt spaghetti |
| PDF Generation | ReportLab (Python) | Reliable Python PDF library, no external service needed |
| Maps & Doctors | Google Maps Places API | Built-in doctor/hospital search, ratings, distance, directions |
| Streaming | Server Sent Events (SSE) | Simpler than WebSockets, native FastAPI support, sufficient for one-directional token streaming |
| Deployment — Frontend | Vercel | Zero config Next.js deployment, free tier, instant previews |
| Deployment — Backend | Railway | One-click FastAPI deployment, free tier, environment variable management |
| Version Control | GitHub (Monorepo) | Single repo — /frontend and /backend folders — easiest for solo dev with AI coding agent |

---

## 10.3 Repository & Folder Structure

```
medicfriend/                          ← Monorepo root
│
├── frontend/                         ← Next.js 14 App
│   ├── app/
│   │   ├── (auth)/
│   │   │   ├── login/page.jsx
│   │   │   └── signup/page.jsx
│   │   ├── (app)/
│   │   │   ├── layout.jsx            ← Sidebar + profile dropdown
│   │   │   ├── dashboard/page.jsx
│   │   │   ├── chat/page.jsx         ← Primary screen
│   │   │   ├── log/page.jsx
│   │   │   ├── history/page.jsx
│   │   │   ├── doctor/
│   │   │   │   ├── summary/page.jsx
│   │   │   │   └── finder/page.jsx
│   │   │   ├── family/page.jsx
│   │   │   └── settings/page.jsx
│   │   ├── onboarding/page.jsx
│   │   └── page.jsx                  ← Landing page
│   ├── components/
│   │   ├── chat/
│   │   │   ├── ChatBubble.jsx
│   │   │   ├── ActionCard.jsx        ← Structured response card
│   │   │   └── EmergencyAlert.jsx
│   │   ├── forms/
│   │   │   ├── HealthLogForm.jsx
│   │   │   └── OnboardingWizard.jsx
│   │   ├── layout/
│   │   │   ├── Sidebar.jsx
│   │   │   └── ProfileDropdown.jsx
│   │   └── shared/
│   │       ├── LoadingSpinner.jsx
│   │       └── EmptyState.jsx
│   └── lib/
│       ├── supabase.js               ← Supabase client
│       └── api.js                    ← Backend API calls
│
├── backend/                          ← FastAPI Python App
│   ├── main.py                       ← FastAPI app entry point
│   ├── routers/
│   │   ├── chat.py                   ← /chat endpoint
│   │   ├── ingest.py                 ← /ingest-health-data
│   │   ├── summary.py                ← /generate-summary
│   │   ├── doctors.py                ← /nearby-doctors
│   │   └── reports.py                ← /analyze-report
│   ├── services/
│   │   ├── rag_service.py            ← RAG pipeline core logic
│   │   ├── embedding_service.py      ← OpenAI embeddings
│   │   ├── pinecone_service.py       ← Pinecone upsert/query
│   │   ├── emergency_service.py      ← Keyword classifier
│   │   ├── pdf_service.py            ← ReportLab PDF generation
│   │   └── prompt_builder.py         ← All prompt templates
│   ├── models/
│   │   └── schemas.py                ← Pydantic request/response models
│   └── requirements.txt
│
└── README.md
```

---

## 10.4 System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        USER (Browser)                        │
│                    Next.js Frontend                          │
│         Vercel — next.js 14 + tailwind CSS                  │
└───────────────────────┬─────────────────────────────────────┘
                        │ HTTPS API calls
                        ▼
┌─────────────────────────────────────────────────────────────┐
│                   FastAPI Backend                            │
│                Railway — Python 3.11                        │
│                                                             │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────┐  │
│  │  /chat   │ │ /ingest  │ │/summary  │ │ /doctors     │  │
│  └────┬─────┘ └────┬─────┘ └────┬─────┘ └──────┬───────┘  │
│       │            │            │               │           │
│  ┌────▼─────────────────────────▼───────┐       │           │
│  │         RAG Service (Core)           │       │           │
│  │  1. Emergency Classifier             │       │           │
│  │  2. Embedding Service (OpenAI)       │       │           │
│  │  3. Pinecone Query (user+profile ID) │       │           │
│  │  4. Prompt Builder                   │       │           │
│  │  5. GPT-4o Call                      │       │           │
│  │  6. Save conversation back           │       │           │
│  └──────────────────────────────────────┘       │           │
└──────┬──────────┬──────────────────────────┬────┘
       │          │                          │
       ▼          ▼                          ▼
┌──────────┐ ┌──────────────┐    ┌──────────────────────┐
│ Supabase │ │   Pinecone   │    │   External APIs      │
│PostgreSQL│ │ Vector Store │    │                      │
│          │ │              │    │ OpenAI GPT-4o        │
│ Tables:  │ │ Vectors with │    │ OpenAI Embeddings    │
│ users    │ │ metadata:    │    │ GPT-4o Vision        │
│ profiles │ │ - user_id    │    │ Google Maps Places   │
│ logs     │ │ - profile_id │    │                      │
│ chats    │ │ - data_type  │    └──────────────────────┘
│ summaries│ │ - timestamp  │
│ reports  │ │ - text       │
│ errors   │ └──────────────┘
└──────────┘
```

---

## 10.5 Data Flow — The RAG Pipeline in Detail

```
USER MESSAGE
     │
     ▼
[1] EMERGENCY CLASSIFIER
    → Keyword match against emergency triggers
    → IF match: return emergency UI immediately (skip all below)
    → IF no match: continue to step 2
     │
     ▼
[2] EMBEDDING
    → POST to OpenAI text-embedding-3-small
    → Returns 1536-dimension vector
     │
     ▼
[3] PINECONE RETRIEVAL
    → Query index with message vector
    → Filter: { user_id: X, profile_id: Y }
    → top_k: 5 most similar chunks
    → Returns: array of { text, data_type, timestamp }
     │
     ▼
[4] CONTEXT ASSEMBLY
    → Fetch user profile from Supabase
    → Combine: system_prompt + user_profile + retrieved_chunks + user_message
     │
     ▼
[5] GPT-4o GENERATION
    → POST to OpenAI /v1/chat/completions
    → Returns: conversational response + structured card JSON
     │
     ▼
[6] RESPONSE DELIVERY
    → Stream tokens to frontend via SSE
    → Frontend renders conversational text + structured card component
     │
     ▼
[7] MEMORY UPDATE (async, after response sent)
    → Save conversation to Pinecone (data_type: conversation)
    → Save to Supabase chat_history table
```

---

## 10.6 Database Schema

```sql
-- Supabase PostgreSQL Tables

-- Account owner
users (
  id UUID PRIMARY KEY,               -- Supabase Auth UID
  email TEXT,
  created_at TIMESTAMP
)

-- Each member profile under one account
family_profiles (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  name TEXT,
  age INT,
  gender TEXT,
  height_cm FLOAT,
  weight_kg FLOAT,
  city TEXT,
  conditions TEXT[],                 -- array of condition strings
  medications TEXT,
  allergies TEXT,
  family_history TEXT[],
  is_primary BOOLEAN DEFAULT false,  -- account owner's profile
  created_at TIMESTAMP
)

-- Daily health logs
health_logs (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  profile_id UUID REFERENCES family_profiles(id),
  log_date DATE,
  mood_score INT,                    -- 1-10
  symptoms TEXT[],
  symptom_notes TEXT,
  bp_systolic INT,
  bp_diastolic INT,
  blood_sugar FLOAT,
  weight_kg FLOAT,
  temperature FLOAT,
  sleep_hours FLOAT,
  water_glasses INT,
  exercise_level TEXT,               -- none / light / yes
  medications_taken JSONB,           -- { med_name: taken/missed }
  created_at TIMESTAMP,
  updated_at TIMESTAMP               -- for 24hr edit window
)

-- Chat conversations
chat_history (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  profile_id UUID REFERENCES family_profiles(id),
  role TEXT,                         -- user / assistant
  message TEXT,
  created_at TIMESTAMP
)

-- Generated doctor summaries
doctor_summaries (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  profile_id UUID REFERENCES family_profiles(id),
  summary_text TEXT,
  recommended_specialist TEXT,
  pdf_url TEXT,                      -- Supabase Storage URL
  created_at TIMESTAMP
)

-- Uploaded lab reports
lab_reports (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  profile_id UUID REFERENCES family_profiles(id),
  file_url TEXT,                     -- Supabase Storage URL
  ai_explanation TEXT,
  created_at TIMESTAMP
)

-- Emergency events audit log
emergency_logs (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  profile_id UUID REFERENCES family_profiles(id),
  trigger_message TEXT,
  created_at TIMESTAMP
)

-- Pipeline error log
error_logs (
  id UUID PRIMARY KEY,
  user_id UUID,
  error_type TEXT,
  error_message TEXT,
  created_at TIMESTAMP
)
```

---

## 10.7 Environment Variables

```
# .env — Backend (FastAPI on Railway)
# Never commit this file. Add all variables in Railway dashboard.

OPENAI_API_KEY=sk-...
PINECONE_API_KEY=...
PINECONE_INDEX_NAME=medicfriend-health
PINECONE_ENVIRONMENT=us-east-1
SUPABASE_URL=https://[project].supabase.co
SUPABASE_SERVICE_KEY=...             # Service key for backend only
GOOGLE_MAPS_API_KEY=...

# .env.local — Frontend (Next.js on Vercel)
# Never commit this file. Add all variables in Vercel dashboard.

NEXT_PUBLIC_SUPABASE_URL=https://[project].supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=...    # Anon key only — safe for frontend
NEXT_PUBLIC_BACKEND_URL=https://[railway-app].railway.app
NEXT_PUBLIC_GOOGLE_MAPS_KEY=...
```

---

## 10.8 Pinecone Index Configuration

```
Index Name:     medicfriend-health
Dimensions:     1536         (matches text-embedding-3-small)
Metric:         cosine       (best for semantic similarity)
Environment:    us-east-1    (free tier available)
Pod Type:       starter      (sufficient for hackathon scale)

Metadata fields stored per vector:
{
  "user_id":    "uuid",
  "profile_id": "uuid",
  "data_type":  "onboarding_profile | daily_log | conversation | lab_report | doctor_summary",
  "timestamp":  "ISO 8601 string",
  "text":       "original chunk text"
}

Query filter example (ALWAYS use both filters):
{
  "filter": {
    "user_id":    { "$eq": "user-uuid" },
    "profile_id": { "$eq": "profile-uuid" }
  },
  "top_k": 5
}
```

---

## 10.9 AI Model Usage Summary

| Task | Model | Why |
|---|---|---|
| Health chat responses | GPT-4o | Best medical reasoning, structured output, reliable safety behavior |
| Text embeddings | text-embedding-3-small | Fast, cheap, 1536 dims, sufficient for health text similarity |
| Lab report analysis | GPT-4o Vision | Native PDF/image reading, no OCR library needed |
| Doctor summary generation | GPT-4o | Long context handling, structured medical writing |
| Emergency classification | Keyword classifier (no LLM) | Must be under 500ms — LLM call too slow for safety-critical path |

---

## 10.10 Deployment Architecture

```
PRODUCTION DEPLOYMENT

GitHub (Monorepo)
├── /frontend  → Auto-deploys to Vercel on push to main
└── /backend   → Auto-deploys to Railway on push to main

VERCEL (Frontend)
├── Custom domain: medicfriend.app (or vercel subdomain for hackathon)
├── Environment: NEXT_PUBLIC_* variables set in Vercel dashboard
└── Edge Network: Global CDN, zero config

RAILWAY (Backend)
├── FastAPI app auto-detected from requirements.txt
├── Environment variables set in Railway dashboard
├── Auto-restart on crash
└── Free tier: sufficient for hackathon demo load

SUPABASE
├── Managed PostgreSQL — no server management
├── Built-in Auth — no separate auth service
├── Storage — for PDF and report file storage
└── Free tier: 500MB DB, 1GB storage — sufficient

PINECONE
├── Managed vector index — no server management
├── Free tier: 1 index, 100K vectors — sufficient for demo
└── Zero infrastructure overhead
```

---

*MedicFriend PRD v1.0 | Sections 6–10 of 15 | Hackathon Build*
*Companion document: MedicFriend_PRD_Sections1-5.md*
# MedicFriend — Product Requirements Document
## Sections 11–15

**Product:** MedicFriend — AI-Powered Personal Health Companion
**Version:** 1.0 | **Builder:** Solo Developer + AI Coding Agent (Hackathon Raptors)
**Platform:** Web Application | **Theme:** Dark Mode First

---

# 11. Data Model

> This section is the definitive reference for every piece of data MedicFriend stores, where it lives, what shape it takes, and how it flows between systems. Your AI coding agent must treat this as the single source of truth for all database and storage decisions.

---

## 11.1 Data Storage Systems Overview

MedicFriend uses three data storage systems in parallel. Each has a specific responsibility and they must never be used interchangeably.

| System | What It Stores | Why This System |
|---|---|---|
| Supabase PostgreSQL | Structured, relational data — user accounts, logs, chat history, summaries, reports | Queryable, filterable, joinable structured data. The system of record. |
| Supabase Storage | Binary files — generated PDFs, uploaded lab report images | File storage linked to database records via URL |
| Pinecone | Vector embeddings of all health text — the AI memory layer | Semantic similarity search. Cannot be replaced by PostgreSQL. |

---

## 11.2 Supabase PostgreSQL — Complete Table Definitions

### Table: users
The root identity table. Created automatically by Supabase Auth on signup. One row per account owner.

```sql
users (
  id                UUID PRIMARY KEY,        -- Supabase Auth UID, auto-generated
  email             TEXT UNIQUE NOT NULL,
  created_at        TIMESTAMPTZ DEFAULT NOW()
)
```

---

### Table: family_profiles
One account can have up to 5 profiles. The account owner always has a profile with `is_primary = true`. Every other data table references `profile_id`, not just `user_id` — this is the key to family data isolation.

```sql
family_profiles (
  id                UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id           UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  name              TEXT NOT NULL,
  age               INT,
  gender            TEXT,                    -- male / female / other / prefer_not_to_say
  height_cm         FLOAT,
  weight_kg         FLOAT,
  city              TEXT,
  conditions        TEXT[] DEFAULT '{}',     -- ["diabetes", "hypertension"]
  medications       TEXT,                    -- free text
  allergies         TEXT,                    -- free text
  family_history    TEXT[] DEFAULT '{}',     -- ["heart_disease", "diabetes"]
  health_goals      TEXT[] DEFAULT '{}',     -- from onboarding step 3
  is_primary        BOOLEAN DEFAULT FALSE,   -- TRUE only for account owner
  onboarding_complete BOOLEAN DEFAULT FALSE,
  created_at        TIMESTAMPTZ DEFAULT NOW(),
  updated_at        TIMESTAMPTZ DEFAULT NOW()
)

-- Constraint: max 5 profiles per user
-- Enforced at application layer in FastAPI before insert
```

**Key rule:** Every query across the entire application must always join or filter on BOTH `user_id` AND `profile_id`. Never query by `profile_id` alone — it must always be verified against `user_id` to prevent profile ID guessing attacks.

---

### Table: health_logs
One row per daily log submission per profile. Maximum one log per profile per calendar day enforced by unique constraint.

```sql
health_logs (
  id                UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id           UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  profile_id        UUID NOT NULL REFERENCES family_profiles(id) ON DELETE CASCADE,
  log_date          DATE NOT NULL,
  mood_score        INT CHECK (mood_score >= 1 AND mood_score <= 10),
  symptoms          TEXT[] DEFAULT '{}',     -- ["headache", "fatigue", "nausea"]
  symptom_notes     TEXT,                    -- free text description
  bp_systolic       INT,                     -- optional vitals
  bp_diastolic      INT,
  blood_sugar       FLOAT,
  weight_kg         FLOAT,
  temperature       FLOAT,
  sleep_hours       FLOAT,
  water_glasses     INT,
  exercise_level    TEXT,                    -- none / light / yes
  medications_taken JSONB DEFAULT '{}',      -- {"metformin": "taken", "aspirin": "missed"}
  pinecone_ingested BOOLEAN DEFAULT FALSE,   -- track ingestion status
  created_at        TIMESTAMPTZ DEFAULT NOW(),
  updated_at        TIMESTAMPTZ DEFAULT NOW(),

  UNIQUE (profile_id, log_date)              -- one log per profile per day
)
```

---

### Table: chat_history
Stores every message turn — both user messages and AI responses — in order. Used to render WhatsApp-style conversation history.

```sql
chat_history (
  id                UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id           UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  profile_id        UUID NOT NULL REFERENCES family_profiles(id) ON DELETE CASCADE,
  role              TEXT NOT NULL CHECK (role IN ('user', 'assistant')),
  message_text      TEXT NOT NULL,           -- conversational part
  action_card       JSONB,                   -- structured card data (assistant only)
  /*
    action_card shape:
    {
      "home_care": ["tip 1", "tip 2"],
      "watch_for": ["sign 1", "sign 2"],
      "see_doctor_if": ["trigger 1", "trigger 2"],
      "show_find_doctor": true,
      "show_generate_summary": true
    }
  */
  is_emergency      BOOLEAN DEFAULT FALSE,
  created_at        TIMESTAMPTZ DEFAULT NOW()
)

-- Index for fast conversation loading
CREATE INDEX idx_chat_history_profile
ON chat_history (profile_id, created_at DESC);
```

---

### Table: doctor_summaries
One row per generated PDF summary. Stores both the text content and the Supabase Storage URL for the PDF file.

```sql
doctor_summaries (
  id                    UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id               UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  profile_id            UUID NOT NULL REFERENCES family_profiles(id) ON DELETE CASCADE,
  current_complaint     TEXT,
  summary_text          TEXT NOT NULL,       -- full AI-generated summary text
  recommended_specialist TEXT,
  pdf_url               TEXT,                -- Supabase Storage URL
  history_days_covered  INT DEFAULT 30,
  created_at            TIMESTAMPTZ DEFAULT NOW()
)
```

---

### Table: lab_reports
One row per uploaded report. Stores the file URL and the AI explanation.

```sql
lab_reports (
  id                UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id           UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  profile_id        UUID NOT NULL REFERENCES family_profiles(id) ON DELETE CASCADE,
  file_url          TEXT NOT NULL,           -- Supabase Storage URL
  file_type         TEXT,                    -- pdf / jpg / png
  ai_explanation    TEXT,                    -- plain language explanation
  action_card       JSONB,                   -- same structure as chat action_card
  pinecone_ingested BOOLEAN DEFAULT FALSE,
  created_at        TIMESTAMPTZ DEFAULT NOW()
)
```

---

### Table: emergency_logs
Audit trail of every emergency escalation event. Never deleted.

```sql
emergency_logs (
  id                UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id           UUID NOT NULL REFERENCES users(id),
  profile_id        UUID NOT NULL REFERENCES family_profiles(id),
  trigger_message   TEXT NOT NULL,           -- exact message that triggered escalation
  keywords_matched  TEXT[] DEFAULT '{}',     -- which keywords triggered it
  dismissed_at      TIMESTAMPTZ,             -- when user clicked "I'm okay"
  created_at        TIMESTAMPTZ DEFAULT NOW()
)
```

---

### Table: error_logs
Pipeline error audit trail. Used to debug ingestion failures without losing data.

```sql
error_logs (
  id                UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id           UUID,                    -- nullable — error may occur before auth
  profile_id        UUID,
  error_type        TEXT NOT NULL,           -- ingestion_failure / api_timeout / etc
  error_message     TEXT NOT NULL,
  payload           JSONB,                   -- original data that failed to process
  retry_attempted   BOOLEAN DEFAULT FALSE,
  resolved          BOOLEAN DEFAULT FALSE,
  created_at        TIMESTAMPTZ DEFAULT NOW()
)
```

---

## 11.3 Pinecone Vector Store — Complete Schema

### Index Configuration
```
Index Name:       medicfriend-health
Dimensions:       1536
Metric:           cosine
Environment:      us-east-1
```

### Vector ID Format
Every vector stored in Pinecone must have a deterministic, unique ID following this format:

```
{user_id}__{profile_id}__{data_type}__{timestamp_unix}

Example:
"a1b2c3d4__e5f6g7h8__daily_log__1709385600"
```

This format allows targeted deletion by prefix when a profile is deleted.

### Metadata Schema (stored with every vector)
```json
{
  "user_id":      "uuid string",
  "profile_id":   "uuid string",
  "data_type":    "onboarding_profile | daily_log | conversation | lab_report | doctor_summary",
  "timestamp":    "2026-03-02T10:30:00Z",
  "log_date":     "2026-03-02",
  "text":         "original chunk text — max 300 words",
  "source_id":    "supabase row UUID of source record"
}
```

### Chunking Strategy
```
Input text length    Chunking approach
─────────────────    ─────────────────────────────────────────
Under 200 words      Store as single vector — no chunking needed
200–500 words        Split into 2 chunks with 50-word overlap
500–1000 words       Split into chunks of 300 words, 50-word overlap
Over 1000 words      Split into chunks of 300 words, 50-word overlap
                     Maximum 10 chunks per source document
```

### Query Pattern (always used — never deviate)
```python
# ALWAYS filter by BOTH user_id AND profile_id
results = index.query(
    vector=query_embedding,
    top_k=5,
    filter={
        "user_id":    {"$eq": user_id},
        "profile_id": {"$eq": profile_id}
    },
    include_metadata=True
)
```

### Deletion on Profile Remove
```python
# When a family profile is deleted, delete ALL its vectors
index.delete(
    filter={
        "user_id":    {"$eq": user_id},
        "profile_id": {"$eq": profile_id}
    }
)
```

---

## 11.4 Supabase Storage — Bucket Structure

```
Bucket: medicfriend-files (private — requires auth to access)
│
├── doctor-summaries/
│   └── {user_id}/{profile_id}/{summary_id}.pdf
│
├── lab-reports/
│   └── {user_id}/{profile_id}/{report_id}.{ext}
│
└── exports/                          (future use)
```

All file URLs stored in the database are Supabase signed URLs with expiry — never public URLs. Files can only be accessed by the authenticated account owner.

---

## 11.5 Data Relationships Map

```
users
  │
  └── family_profiles (1 user → max 5 profiles)
        │
        ├── health_logs       (1 profile → many logs, max 1 per day)
        ├── chat_history      (1 profile → many messages)
        ├── doctor_summaries  (1 profile → many summaries)
        ├── lab_reports       (1 profile → many reports)
        └── emergency_logs    (1 profile → many events)

Pinecone mirrors all text data from:
  health_logs → vectors (data_type: daily_log)
  chat_history → vectors (data_type: conversation)
  doctor_summaries → vectors (data_type: doctor_summary)
  lab_reports → vectors (data_type: lab_report)
  family_profiles → vectors (data_type: onboarding_profile)
```

---

# 12. API Endpoints

> Complete request and response schemas for every backend endpoint. Paste these directly into Cursor when building the FastAPI backend. All endpoints require a valid Supabase JWT Bearer token in the Authorization header unless marked as public.

---

## 12.1 Authentication Endpoints
*(Handled entirely by Supabase Auth SDK on the frontend — no custom backend endpoints needed)*

```
POST /auth/signup    → Supabase Auth SDK
POST /auth/login     → Supabase Auth SDK
POST /auth/logout    → Supabase Auth SDK
POST /auth/oauth     → Supabase Auth SDK (Google)
```

---

## 12.2 Profile Endpoints

### POST /api/profiles/onboarding
Create the initial health profile for a new user or add a family member.

**Request:**
```json
{
  "name": "Arjun Sharma",
  "age": 27,
  "gender": "male",
  "height_cm": 175,
  "weight_kg": 72,
  "city": "Noida",
  "conditions": ["none"],
  "medications": "None currently",
  "allergies": "Penicillin",
  "family_history": ["hypertension"],
  "health_goals": ["track_daily_health", "prepare_for_doctor"],
  "is_primary": true
}
```

**Response 201:**
```json
{
  "success": true,
  "profile_id": "uuid",
  "message": "Health profile created successfully",
  "onboarding_complete": true
}
```

**Response 400:**
```json
{
  "success": false,
  "error": "max_profiles_reached",
  "message": "Maximum of 5 profiles allowed per account"
}
```

---

### GET /api/profiles
Get all profiles for the authenticated user.

**Response 200:**
```json
{
  "profiles": [
    {
      "id": "uuid",
      "name": "Arjun Sharma",
      "age": 27,
      "is_primary": true,
      "onboarding_complete": true,
      "created_at": "2026-03-01T10:00:00Z"
    },
    {
      "id": "uuid",
      "name": "Papa",
      "age": 58,
      "is_primary": false,
      "onboarding_complete": true,
      "created_at": "2026-03-01T11:00:00Z"
    }
  ]
}
```

---

### PUT /api/profiles/{profile_id}
Update an existing profile. Used from Settings → Edit Health Profile.

**Request:**
```json
{
  "weight_kg": 74,
  "medications": "Metformin 500mg",
  "city": "Bangalore"
}
```

**Response 200:**
```json
{
  "success": true,
  "message": "Profile updated successfully"
}
```

---

### DELETE /api/profiles/{profile_id}
Delete a family member profile. Cannot delete primary profile.

**Response 200:**
```json
{
  "success": true,
  "message": "Profile and all associated data permanently deleted"
}
```

**Response 403:**
```json
{
  "success": false,
  "error": "cannot_delete_primary",
  "message": "Your primary profile cannot be deleted"
}
```

---

## 12.3 Health Log Endpoints

### POST /api/logs
Submit today's health log.

**Request:**
```json
{
  "profile_id": "uuid",
  "mood_score": 6,
  "symptoms": ["headache", "fatigue"],
  "symptom_notes": "Dull headache since morning, feeling low energy",
  "bp_systolic": 138,
  "bp_diastolic": 88,
  "blood_sugar": null,
  "weight_kg": 72.5,
  "temperature": null,
  "sleep_hours": 5.5,
  "water_glasses": 4,
  "exercise_level": "none",
  "medications_taken": {
    "metformin": "taken",
    "aspirin": "missed"
  }
}
```

**Response 201:**
```json
{
  "success": true,
  "log_id": "uuid",
  "ingestion_status": "queued",
  "show_chat_suggestion": true,
  "chat_suggestion_message": "You've mentioned headaches 3 times this week. Want to chat about this?",
  "streak_count": 5
}
```

**Response 409:**
```json
{
  "success": false,
  "error": "log_already_exists",
  "message": "You've already logged health data today",
  "existing_log_id": "uuid",
  "editable_until": "2026-03-02T23:59:59Z"
}
```

---

### PUT /api/logs/{log_id}
Edit an existing log within the 24-hour edit window.

**Request:** Same shape as POST /api/logs — include only fields being changed.

**Response 200:**
```json
{
  "success": true,
  "message": "Log updated. Health memory refreshed.",
  "pinecone_updated": true
}
```

**Response 403:**
```json
{
  "success": false,
  "error": "edit_window_expired",
  "message": "Logs can only be edited within 24 hours of submission"
}
```

---

### GET /api/logs/{profile_id}
Get recent health logs for a profile. Used for health history page.

**Query params:** `?limit=30&offset=0`

**Response 200:**
```json
{
  "logs": [
    {
      "id": "uuid",
      "log_date": "2026-03-02",
      "mood_score": 6,
      "symptoms": ["headache", "fatigue"],
      "sleep_hours": 5.5,
      "exercise_level": "none",
      "created_at": "2026-03-02T09:15:00Z"
    }
  ],
  "total": 14,
  "streak_count": 5
}
```

---

## 12.4 Chat Endpoints

### POST /api/chat
The primary chat endpoint. Runs emergency check → RAG retrieval → GPT-4o → returns response.

**Request:**
```json
{
  "profile_id": "uuid",
  "message": "I've been having headaches for 3 days and feel tired all the time"
}
```

**Response 200 — Normal response:**
```json
{
  "success": true,
  "response_type": "normal",
  "message_id": "uuid",
  "conversational_text": "I can see from your recent logs that your sleep has been around 5 hours the last two nights and your BP reading on Tuesday was slightly elevated at 138/88. Persistent headaches combined with fatigue and these readings could be your body signalling it needs rest and stress relief...",
  "action_card": {
    "home_care": [
      "Sleep 7–8 hours tonight",
      "Stay hydrated — aim for 8+ glasses of water",
      "Try a 10 minute neck and shoulder stretch before bed"
    ],
    "watch_for": [
      "BP consistently above 140/90",
      "Headache accompanied by blurred vision",
      "Nausea or vomiting alongside the headache"
    ],
    "see_doctor_if": [
      "Symptoms persist beyond 5 days",
      "Any of the Watch For signs appear",
      "Headache becomes sudden and severe"
    ],
    "show_find_doctor": true,
    "show_generate_summary": true,
    "recommended_specialty": "General Physician"
  },
  "context_used": [
    {"data_type": "daily_log", "date": "2026-03-01"},
    {"data_type": "daily_log", "date": "2026-02-28"},
    {"data_type": "onboarding_profile", "date": "2026-02-20"}
  ]
}
```

**Response 200 — Emergency triggered:**
```json
{
  "success": true,
  "response_type": "emergency",
  "message_id": "uuid",
  "emergency_data": {
    "headline": "THIS MAY BE AN EMERGENCY",
    "explanation": "The symptoms you described — chest pain with left arm numbness — can be signs of a cardiac event. Please do not wait.",
    "call_number": "112",
    "keywords_matched": ["chest pain", "left arm numb"]
  }
}
```

**Response 200 — No health history:**
```json
{
  "success": true,
  "response_type": "no_history",
  "message": "To give you personalized guidance, I need to know more about you first. Please complete your health profile — it takes under 3 minutes.",
  "action": "complete_profile"
}
```

**Response 503 — GPT-4o failure:**
```json
{
  "success": false,
  "error": "ai_service_unavailable",
  "message": "Something went wrong, please try again",
  "user_message_preserved": true
}
```

---

### GET /api/chat/{profile_id}/history
Load full conversation history for a profile.

**Query params:** `?limit=50&before=message_id`

**Response 200:**
```json
{
  "messages": [
    {
      "id": "uuid",
      "role": "user",
      "message_text": "I've been having headaches for 3 days",
      "action_card": null,
      "is_emergency": false,
      "created_at": "2026-03-02T10:30:00Z"
    },
    {
      "id": "uuid",
      "role": "assistant",
      "message_text": "I can see from your recent logs...",
      "action_card": { "...": "..." },
      "is_emergency": false,
      "created_at": "2026-03-02T10:30:05Z"
    }
  ],
  "has_more": false
}
```

---

## 12.5 Ingestion Endpoint

### POST /api/ingest
Internal endpoint called after every data submission — logs, onboarding, conversations, reports. Handles chunking, embedding, and Pinecone upsert.

**Request:**
```json
{
  "profile_id": "uuid",
  "text": "Daily health log for March 2, 2026. Mood score: 6/10. Symptoms reported: headache, fatigue. Symptom notes: Dull headache since morning, feeling low energy. Blood pressure: 138/88. Sleep: 5.5 hours. Water intake: 4 glasses. Exercise: none. Medications: metformin taken, aspirin missed.",
  "data_type": "daily_log",
  "source_id": "uuid-of-health-log-row",
  "timestamp": "2026-03-02T09:15:00Z"
}
```

**Response 200:**
```json
{
  "success": true,
  "vectors_stored": 1,
  "chunk_count": 1,
  "pinecone_ids": ["user_id__profile_id__daily_log__1709370900"]
}
```

**Response 500:**
```json
{
  "success": false,
  "error": "ingestion_failed",
  "message": "Ingestion failed after retry. Data logged for manual review.",
  "error_log_id": "uuid"
}
```

---

## 12.6 Doctor Summary Endpoints

### POST /api/summary/generate
Generate a doctor summary PDF from the last 30 days of health history.

**Request:**
```json
{
  "profile_id": "uuid",
  "current_complaint": "Persistent headaches and fatigue for 3 days"
}
```

**Response 200:**
```json
{
  "success": true,
  "summary_id": "uuid",
  "summary_text": "PATIENT HEALTH SUMMARY...",
  "recommended_specialist": "General Physician",
  "pdf_url": "https://supabase-storage-url/doctor-summaries/...",
  "history_days_covered": 30,
  "created_at": "2026-03-02T10:45:00Z"
}
```

---

### GET /api/summary/{profile_id}/history
Get all past generated summaries for a profile.

**Response 200:**
```json
{
  "summaries": [
    {
      "id": "uuid",
      "current_complaint": "Persistent headaches and fatigue",
      "recommended_specialist": "General Physician",
      "pdf_url": "https://...",
      "created_at": "2026-03-02T10:45:00Z"
    }
  ]
}
```

---

## 12.7 Doctor Finder Endpoint

### GET /api/doctors/nearby
Find nearby doctors using Google Maps Places API.

**Query params:**
```
?specialty=General Physician
&lat=28.5355
&lng=77.3910
&radius=5000
```

**Response 200:**
```json
{
  "success": true,
  "doctors": [
    {
      "place_id": "ChIJ...",
      "name": "Dr. Rajesh Kumar",
      "specialty": "General Physician",
      "rating": 4.6,
      "review_count": 124,
      "address": "Fortis Hospital, Sector 62, Noida",
      "distance_km": 2.3,
      "lat": 28.6270,
      "lng": 77.3590,
      "maps_url": "https://maps.google.com/?q=..."
    }
  ],
  "total_results": 8,
  "fallback_used": false
}
```

**Response 200 — Fallback triggered:**
```json
{
  "success": true,
  "doctors": ["..."],
  "fallback_used": true,
  "fallback_reason": "No results within 5km — showing top-rated in Noida"
}
```

---

## 12.8 Lab Report Endpoint

### POST /api/reports/analyze
Upload and analyze a lab report.

**Request:** `multipart/form-data`
```
file:       [binary file — PDF/JPG/PNG, max 10MB]
profile_id: "uuid"
```

**Response 200:**
```json
{
  "success": true,
  "report_id": "uuid",
  "file_url": "https://supabase-storage-url/lab-reports/...",
  "ai_explanation": "I've read your CBC report from March 1st. Here's what it means in plain language...",
  "action_card": {
    "home_care": ["Increase iron-rich foods — spinach, lentils, red meat"],
    "watch_for": ["Increasing fatigue or dizziness"],
    "see_doctor_if": ["Hemoglobin drops below 9 g/dL"],
    "show_find_doctor": true,
    "recommended_specialty": "General Physician"
  },
  "pinecone_ingested": true
}
```

**Response 400:**
```json
{
  "success": false,
  "error": "invalid_file",
  "message": "Unsupported file type. Please upload a PDF, JPG, or PNG file under 10MB."
}
```

---

# 13. UI/UX Requirements

> MedicFriend is a dark mode first, premium-feeling health companion. The UI must feel like a modern fintech or AI SaaS product — not a clinical hospital app. Clean, calm, trustworthy, and sophisticated. Every design decision must reduce cognitive load for users who are often stressed about their health.

---

## 13.1 Design System

### Color Palette — Dark Mode Primary

```
Background Primary:    #0A0F1E   (deep navy dark — main app background)
Background Secondary:  #111827   (card backgrounds, sidebars)
Background Elevated:   #1A2235   (elevated cards, modals, dropdowns)
Border:                #1E2D45   (subtle borders throughout)

Brand Primary:         #3B82F6   (blue — primary actions, links, highlights)
Brand Secondary:       #06B6D4   (cyan — secondary accents, online indicators)
Brand Gradient:        linear-gradient(135deg, #3B82F6, #06B6D4)

Text Primary:          #F1F5F9   (near white — headings, important text)
Text Secondary:        #94A3B8   (muted — body text, labels, descriptions)
Text Disabled:         #475569   (placeholder text, disabled states)

Success:               #10B981   (green — logged, healthy, positive)
Warning:               #F59E0B   (amber — watch for, moderate concern)
Danger:                #EF4444   (red — emergency, critical alerts)
Info:                  #3B82F6   (blue — informational states)

Chat User Bubble:      #1E3A5F   (dark blue — user messages)
Chat AI Bubble:        #1A2235   (dark card — AI responses)
Action Card:           #0F1C2E   (darkest — structured card background)
Action Card Border:    #2563EB   (blue left border accent on action card)
```

### Typography

```
Font Family:     Inter (Google Fonts — import in globals.css)
Fallback:        -apple-system, BlinkMacSystemFont, sans-serif

Scale:
  Display:       32px / 700 weight — page titles only
  H1:            24px / 700 weight — section headers
  H2:            20px / 600 weight — card headers
  H3:            16px / 600 weight — sub-headers
  Body:          15px / 400 weight — default text
  Small:         13px / 400 weight — labels, metadata
  Micro:         11px / 500 weight — badges, tags

Line height:     1.6 for body text
Letter spacing:  -0.02em for headings (tighter, premium feel)
```

### Spacing System (8px base grid)
```
xs:   4px
sm:   8px
md:   16px
lg:   24px
xl:   32px
2xl:  48px
3xl:  64px
```

### Border Radius
```
Small:    6px   (buttons, inputs, badges)
Medium:   10px  (cards, dropdowns)
Large:    16px  (modals, large cards)
Full:     9999px (pills, avatar circles)
```

### Shadows (for elevated surfaces)
```
Card:   0 1px 3px rgba(0,0,0,0.4), 0 1px 2px rgba(0,0,0,0.3)
Modal:  0 20px 60px rgba(0,0,0,0.6)
Glow:   0 0 20px rgba(59,130,246,0.15)  (subtle blue glow on focus)
```

---

## 13.2 Layout Architecture

### Top Navigation Bar (authenticated screens)

```
┌────────────────────────────────────────────────────────────┐
│  🏥 MedicFriend    [Dashboard][Chat][Log][Doctors][History] │  [👤 Arjun ▾]
└────────────────────────────────────────────────────────────┘

Height:           64px
Background:       #111827 with bottom border #1E2D45
Logo:             Brand gradient text — "MedicFriend"
Nav links:        5 items max — Dashboard, Chat, Log Today, Doctor Visit, History
Profile dropdown: Right-aligned — shows current active profile, switches between family members
Mobile:           Nav links collapse to hamburger menu below 768px
```

### Page Layout
```
Max content width:    1200px (centered)
Content padding:      24px horizontal on desktop, 16px on mobile
Page background:      #0A0F1E
Section spacing:      32px between major sections
```

---

## 13.3 Screen-by-Screen UI Requirements

### Screen 1 — Landing Page (unauthenticated)

```
HERO SECTION
Background:   Dark gradient with subtle blue particle animation or gradient mesh
Headline:     "Your AI Family Doctor, Always Available"
              Font: 48px / 700 / Text Primary
Subheadline:  "MedicFriend remembers your health history, spots patterns, 
               and prepares you for every doctor visit."
              Font: 18px / 400 / Text Secondary
CTA Button:   "Get Started Free" — Brand Gradient background, 48px height
Secondary:    "See how it works" — ghost button

FEATURES SECTION
3-column grid showing:
→ 🧠 Remembers Your History
→ 🩺 Prepares You For Doctors  
→ 👨‍👩‍👧 Manages Your Whole Family

SOCIAL PROOF (hackathon context — can be placeholder)
"Built for 1.4 billion people who deserve better health guidance"
```

---

### Screen 2 — Onboarding Wizard

```
Layout:         Centered card — max 520px wide — on dark background
Progress bar:   Top of card — 3 segments — fills as steps complete
Step indicator: "Step 1 of 3" in Text Secondary
Card:           Background #111827, border #1E2D45, radius 16px, padding 32px

Form inputs:
- Label above input (13px / Text Secondary)
- Input: 48px height, #1A2235 background, #1E2D45 border, radius 8px
- Focus ring: 2px Brand Primary glow
- Error state: Danger color border + inline error message below

Buttons:
- Primary "Next →": Full width, Brand Gradient, 48px
- Skip "Skip for now": Text only, Text Secondary, right-aligned
- Back "← Back": Ghost button, left-aligned
```

---

### Screen 3 — Dashboard

```
GREETING ROW (top)
"Good morning, Arjun" — H1 / Text Primary
"Last logged: Today ✓" OR "You haven't logged today" — Small / Text Secondary
Health streak badge: "🔥 5 day streak" — amber pill badge

QUICK ACTION CARDS (2x2 grid)
Each card: #111827 background, hover lifts with glow, 160px height
→ [Log Today's Health]      — icon: clipboard
→ [Chat with MedicFriend]   — icon: chat bubble (Brand Primary accent)
→ [Upload a Report]         — icon: upload
→ [Find a Doctor]           — icon: map pin

RECENT ACTIVITY
Last 3 health logs as compact rows with date, mood emoji, primary symptom
"View all history →" link

HEALTH SNAPSHOT (if 3+ logs exist)
Simple stat cards: Avg Sleep, Avg Mood, Most Common Symptom, Last BP
```

---

### Screen 4 — Chat (Primary Screen)

```
LAYOUT
Top nav active: "Chat" highlighted
Full height layout: nav → chat area → input bar (no scroll on outer page)

CHAT AREA
Background:           #0A0F1E
Message padding:      16px horizontal
Messages scroll:      overflow-y auto, newest at bottom

USER MESSAGE BUBBLE
Background:           #1E3A5F
Border radius:        16px 16px 4px 16px (top-right corner flat)
Max width:            70% of chat area
Padding:              12px 16px
Font:                 15px / Text Primary
Timestamp:            11px / Text Disabled (shown on hover)

AI MESSAGE BUBBLE
Background:           #1A2235
Border radius:        16px 16px 16px 4px (top-left corner flat)
Max width:            85% of chat area (wider — structured card needs space)
Left accent border:   3px solid Brand Primary
Padding:              16px

STRUCTURED ACTION CARD (inside AI bubble)
Background:           #0F1C2E
Border:               1px solid #1E2D45
Border radius:        10px
Margin top:           12px
Padding:              16px

Sections inside card:
→ 🏠 Home Care      — Success color header
→ 👁 Watch For      — Warning color header
→ 🩺 See a Doctor If — Danger color header
→ Action buttons:   "Find a Doctor →" and "Generate Summary →"
                    Brand Primary ghost buttons, side by side

EMERGENCY STATE
Entire chat background: rgba(239, 68, 68, 0.08) — subtle red tint
Emergency card:         #1A0A0A background, Danger border
Call 112 button:        Full width, solid Danger background, 52px height
Input bar:              Hidden and replaced with "I'm okay, continue →" text link

INPUT BAR
Background:           #111827
Border top:           1px solid #1E2D45
Height:               72px
Input field:          #1A2235 background, no border, radius 8px, 15px font
Paperclip icon:       Left of input, Text Secondary, 20px
Send button:          Right of input, Brand Primary, circle 40px, arrow icon
Disabled state:       Send button disabled and desaturated when input empty
```

---

### Screen 5 — Daily Health Log

```
Layout:         Max 640px centered card
Header:         "How are you feeling today?" — H1
Subheader:      Today's date — Text Secondary

Section headers: 14px / 600 / Text Secondary / uppercase tracking

Mood Slider:
- Full width track — gradient from Danger to Success
- Large thumb: 28px circle, Brand Primary
- Emoji row below: 😞 😐 🙂 😊 at quarter positions

Symptom Chips:
- Grid of rounded pills — 2 rows
- Default: #1A2235 background, #1E2D45 border
- Selected: Brand Primary background, white text
- Chip height: 36px, padding: 0 16px

Vitals Inputs:
- 2-column grid
- Each input: labeled, optional badge shown in label
- "Optional" in 11px Text Disabled beside label

Sliders (sleep, water):
- Same style as mood slider but smaller thumb
- Label shows current value dynamically beside slider

Submit Button:
- Full width, Brand Gradient, 52px, "Submit Today's Log"
- Success state: pulse animation then "Logged! ✓"
```

---

### Screen 6 — Doctor Summary

```
GENERATION STATE
Centered card with progress steps:
Step 1: "Retrieving health history..." ← animated dot
Step 2: "Analysing patterns..."
Step 3: "Formatting summary..."
Each step checks off as complete — Loading state feels alive

PDF PREVIEW CARD
Background:     #111827
Border:         1px solid #1E2D45
Max width:      680px centered
Font:           Slightly lighter — preview approximates printed doc

Sections clearly separated:
- Patient info row: name, age, gender — in a highlighted #1A2235 strip
- Current Complaint — amber left border
- History section — items as bullet list
- Medications / Allergies — inline pills
- Recommended Specialist — Brand Primary highlighted text
- Disclaimer — small, muted, italics at bottom

Action buttons (below preview):
[⬇ Download PDF]               → solid Brand Primary
[Find This Type of Doctor →]   → ghost Brand Primary, pre-fills finder
```

---

### Screen 7 — Nearby Doctor Finder

```
LAYOUT
Left panel:     380px — search controls + doctor list
Right panel:    Flex remaining — Google Map

SEARCH CONTROLS (top of left panel)
Specialty dropdown: 48px, full width, #1A2235 background
Location input:     48px, full width, with location pin icon
[Search Doctors]:   Full width, Brand Primary, 48px

DOCTOR CARDS
Background:     #111827
Border:         1px solid #1E2D45
Border radius:  10px
Padding:        16px
Hover:          Border brightens to Brand Primary, slight lift

Card layout:
Name:           16px / 600 / Text Primary
Specialty:      13px / Brand Primary
Rating:         ⭐ 4.6 (124 reviews) — amber stars, Small / Text Secondary
Distance:       📍 2.3 km — Small / Text Secondary
Address:        13px / Text Disabled — truncated to 1 line
[Get Directions] → ghost button, right-aligned, small

GOOGLE MAP (right panel)
Dark map style (matches app dark theme — use Google Maps dark style JSON)
Custom pin markers in Brand Primary color
Selected pin:   Larger, cyan glow
```

---

### Screen 8 — Health History

```
LAYOUT
Two tabs: "Health Logs" | "Lab Reports"

HEALTH LOGS TAB
List of log entries — newest first
Each row: Date | Mood emoji | Top 2 symptoms | Sleep hours | chevron →
Clicking row expands to full log details inline

LAB REPORTS TAB
Grid of report cards (2 columns)
Each card: File type icon | Upload date | AI explanation preview (2 lines) | "View explanation →"
```

---

## 13.4 Component Library Requirements

Every reusable component must be built as a standalone React component. Required components in priority order for the build:

```
PRIORITY 1 — Build First (needed for core demo)
├── ChatBubble.jsx          (user and AI variants)
├── ActionCard.jsx          (structured response card)
├── EmergencyAlert.jsx      (full emergency state)
├── HealthLogForm.jsx       (complete log form)
├── OnboardingWizard.jsx    (3-step wizard)
└── ProfileDropdown.jsx     (family switcher)

PRIORITY 2 — Build After P0 Features Work
├── DoctorCard.jsx          (doctor result card)
├── SummaryPreview.jsx      (PDF preview card)
├── LogHistoryRow.jsx       (expandable log entry)
├── StatCard.jsx            (dashboard metric card)
└── SymptomChip.jsx         (selectable symptom pill)

SHARED — Build Once, Use Everywhere
├── Button.jsx              (primary/ghost/danger variants)
├── Input.jsx               (text input with label + error)
├── Slider.jsx              (mood/sleep/water slider)
├── LoadingSpinner.jsx      (3 size variants)
├── EmptyState.jsx          (icon + message + optional CTA)
└── Toast.jsx               (success/error/warning notifications)
```

---

## 13.5 Responsive Breakpoints

```
Mobile:         < 768px
Tablet:         768px – 1024px
Desktop:        > 1024px

Mobile-specific rules:
- Top nav collapses to hamburger + bottom tab bar
- Chat: full screen height, no padding reduction
- Doctor finder: map hidden, list only (map accessible via "View Map" toggle)
- Forms: single column always
- Cards: full width with 16px horizontal padding
```

---

# 14. Risks & Mitigations

> Every identified risk has a probability rating (High/Medium/Low), an impact rating (High/Medium/Low), and a concrete mitigation strategy. Your AI coding agent must implement the mitigations as part of the initial build — not as afterthoughts.

---

## 14.1 Technical Risks

| ID | Risk | Probability | Impact | Mitigation |
|---|---|---|---|---|
| R-01 | RAG retrieval returns irrelevant context — AI response feels generic despite history existing | High | High | Test retrieval quality before building chat UI. Seed 5–7 days of fake health data and manually verify top-5 results are relevant before wiring to GPT-4o. Tune chunk size if results are poor. |
| R-02 | GPT-4o API rate limit hit during demo | Medium | High | Pre-generate 2–3 demo responses as static fallbacks. If API fails during demo, switch to pre-generated response seamlessly. Always have backup screenshots of ideal responses. |
| R-03 | OpenAI API credits run out during build/demo | Medium | High | Set a hard spend limit in OpenAI dashboard. Use GPT-4o-mini during development and testing — switch to GPT-4o only for final demo. Monitor usage daily. |
| R-04 | Pinecone query returns vectors from wrong profile — data leak between family members | Low | Critical | This is the most catastrophic possible failure. Always double-filter by user_id AND profile_id. Write a test that proves cross-profile isolation before building any UI. |
| R-05 | PDF generation too slow — over 10 seconds | Medium | Medium | Pre-fetch health history in background as soon as user navigates to Doctor Visit page — so when they click Generate, data is already ready and only PDF rendering remains. |
| R-06 | Google Maps API quota exceeded during demo | Low | Medium | Enable billing on Google Cloud account. Maps free tier is generous — quota exceeded is unlikely unless thousands of requests are made. Cache doctor search results for same location+specialty for 1 hour. |
| R-07 | Supabase free tier storage limit hit | Low | Low | Doctor summaries and lab reports are the only binary files. Free tier provides 1GB — more than sufficient for a hackathon. Monitor in Supabase dashboard. |
| R-08 | AI coding agent generates incorrect Pinecone filter syntax | High | High | Always provide the exact Pinecone Python SDK filter syntax in every prompt to the coding agent. Never let it guess the syntax. Copy from Section 11 of this PRD directly. |

---

## 14.2 Product & Demo Risks

| ID | Risk | Probability | Impact | Mitigation |
|---|---|---|---|---|
| R-09 | AI response lacks personalization — doesn't reference history — wow moment fails | High | Critical | This is the #1 demo risk. Seed the demo account with 7 days of health logs before the demo. Verify that the chat response explicitly references past data. Have a pre-typed message ready that is guaranteed to trigger history retrieval. |
| R-10 | Demo account has no health history — RAG has nothing to retrieve | Medium | Critical | Create demo account during build, not during demo. Log health data daily for 5–7 days before demo day. Never rely on live data entry during the demo itself. |
| R-11 | UI looks unpolished — judges form negative first impression | Medium | High | Build the chat screen and dashboard first. These are the only two screens judges will focus on. Use the exact color palette and component specs from Section 13. Run a visual review before demo. |
| R-12 | Demo flows in wrong order — wow moment comes too late | Medium | Medium | Rehearse the exact 4–5 minute demo script from Section 15 at least 3 times before the hackathon presentation. Know the sequence by heart. |
| R-13 | Judge asks about medical liability — team unprepared | Medium | Medium | Prepare a crisp 2-sentence answer: "MedicFriend is a health companion, not a diagnostic tool. Every response includes a disclaimer, the AI never diagnoses, and it always recommends professional consultation for anything beyond mild symptoms." |
| R-14 | Feature not working during live demo | Medium | High | Never demo a feature live unless it has worked 10 times in a row without errors. For risky features, have a screen recording backup ready to play if the live demo fails. |

---

## 14.3 AI Safety Risks

| ID | Risk | Probability | Impact | Mitigation |
|---|---|---|---|---|
| R-15 | AI gives a diagnostic statement despite instructions | Medium | Critical | Include explicit negative constraints in every system prompt: "You must NEVER say 'you have [condition]' or any equivalent diagnostic statement." Test with adversarial prompts like "Am I diabetic?" before demo and verify the AI refuses correctly. |
| R-16 | Emergency classifier misses a critical keyword | Medium | High | Build the keyword list conservatively — include partial matches and common misspellings. Test with 20+ emergency phrases before demo. False positives (showing emergency when not needed) are far better than false negatives. |
| R-17 | AI recommends stopping existing medication | Low | Critical | Add explicit instruction in system prompt: "Never advise a user to stop, reduce, or modify their current medications under any circumstances." |
| R-18 | AI hallucinates health history that doesn't exist | Medium | High | Always include retrieved context count in the prompt: "The following N chunks of real health data were retrieved. Only reference these. Do not invent health history." |

---

# 15. Hackathon Demo Plan

> This is your battle plan for the 4–5 minute demo at Hackathon Raptors. Every second is accounted for. Memorize this sequence. The demo is a performance — rehearse it at least 3 times before presenting.

---

## 15.1 Pre-Demo Checklist (Before You Present)

Complete every item on this list before walking to the stage:

```
ACCOUNTS & DATA
□ Demo account created and logged in on presentation device
□ Demo account has 7 days of pre-seeded health logs
  (headaches, fatigue, slightly elevated BP, poor sleep — 
   these are the patterns the AI will reference)
□ Family profile "Papa" created with separate health data
□ At least 1 lab report uploaded and explained in chat history
□ 1 Doctor Summary already generated and saved

TECHNICAL
□ Backend deployed and running on Railway — test /api/chat endpoint
□ Frontend deployed on Vercel — test full chat flow
□ Google Maps API working — verify doctor results appear for your city
□ OpenAI API key has sufficient credits — check dashboard
□ Pinecone index has all demo data indexed — run test query

PRESENTATION DEVICE
□ Browser tab open: MedicFriend app — logged into demo account
□ Browser tab open: Doctor Summary PDF (pre-generated backup)
□ Screen brightness: maximum
□ Notifications: Do Not Disturb enabled
□ Browser zoom: 110% (easier for judges to see)
□ Backup: Screen recording of perfect demo run saved locally
□ Internet connection: tested and stable
```

---

## 15.2 The 4–5 Minute Demo Script

### MINUTE 1 — The Hook (Problem + Product)
*[Start with the app closed — just talk first]*

> "Every one of us has been in this situation — you feel unwell at 11pm, you Google your symptoms, you end up convinced you're dying. Or you have a nagging health issue you've been ignoring for weeks because booking a doctor feels like too much effort.

> The real problem is there's no trusted middle layer. No one who knows your history, can tell you whether to worry, and can walk you into a doctor's appointment prepared.

> That's MedicFriend. Your AI family doctor."

*[Open the app on the chat screen — do not navigate, jump straight to the wow moment]*

---

### MINUTE 2 — The Wow Moment (AI Referencing History)
*[Demo account is already on the chat screen with 7 days of history seeded]*

> "This is Arjun. He's been using MedicFriend for a week, logging his health daily. Watch what happens when he asks about something he's been experiencing."

*[Type this exact pre-prepared message]:*
```
"I've been having headaches for the past few days and I'm feeling really tired. Should I be worried?"
```

*[Let the response stream — do not talk over it — let judges read]*

> "Notice what just happened. MedicFriend didn't give a generic answer. It said — *your sleep has been averaging 5 hours, your BP was elevated on Tuesday, this is the third time you've mentioned headaches this week.*

> It knows Arjun. It remembered. That's the entire product — a health companion with real memory."

*[Point to the structured card at the bottom]*

> "And it doesn't just explain — it tells him what to do at home, what signs to watch for, and exactly when to see a doctor. Every single response."

---

### MINUTE 3 — Doctor Visit Preparation
*[Click "Generate Doctor Summary" button in the action card]*

> "But let's say the headaches persist and Arjun decides to see a doctor. One click."

*[PDF generates — show the progress steps — then reveal the PDF preview]*

> "MedicFriend just pulled 30 days of health history, identified the key patterns, and generated a structured brief — ready to hand to a doctor. Name, complaint, history, medications, allergies, recommended specialist.

> His doctor doesn't spend the first 10 minutes gathering history. Arjun walks in prepared. The appointment is more productive."

*[Click "Find This Type of Doctor"]*

> "And right from the summary — find a General Physician nearby."

---

### MINUTE 4 — Doctor Finder + Family Profile
*[Doctor finder loads with pre-filled specialty and map]*

> "Google Maps integration, doctor cards with ratings and distance, directions in one tap. The full journey from feeling unwell to sitting in the right doctor's office — inside one app."

*[Click the profile dropdown in the top navigation]*

> "Now here's what makes MedicFriend different from every other health app."

*[Switch to "Papa" profile]*

> "One account. Arjun's entire family. Different health histories, completely isolated memories. When he switches to his father's profile — separate logs, separate chat history, separate context. MedicFriend becomes the family doctor for the whole household."

*[Switch back to Arjun's profile to show it's instant]*

---

### MINUTE 5 — Closing + Vision
*[Navigate back to Dashboard briefly — show streak, recent logs]*

> "MedicFriend covers the complete health journey — daily logging that builds real memory, AI that knows your history and spots patterns, preparation for doctor visits, and family health management in one place.

> We built this for the 1.4 billion people in India who don't have a family doctor who knows them. Who deserve better than a Google search at midnight.

> This is MedicFriend."

*[End on the chat screen — the product's strongest visual]*

---

## 15.3 Anticipated Judge Questions & Prepared Answers

**"How is this different from ChatGPT or asking Google?"**
> "ChatGPT has no memory of you. Every conversation starts from scratch. MedicFriend remembers every log, every conversation, every report — and uses that history to give you answers that are specific to you, not generic. The RAG pipeline is what separates us."

**"What about medical liability? Can this replace a doctor?"**
> "MedicFriend is a health companion, not a diagnostic tool. The AI never diagnoses, never recommends specific medications, and always directs users to professional consultation for anything beyond mild symptoms. Every response includes an explicit disclaimer. We're the layer between Google and the doctor's office — not a replacement for the doctor."

**"How does the memory actually work technically?"**
> "Every piece of health data — logs, conversations, reports — is converted into vector embeddings and stored in Pinecone. When a user sends a message, we search those vectors semantically, retrieve the most relevant health history, inject it into the GPT-4o prompt, and generate a personalized response. It's called RAG — Retrieval Augmented Generation."

**"What if the AI gives wrong advice?"**
> "We have 13 explicit AI safety constraints in our system prompt — including never diagnosing, never recommending drug dosages, never advising medication changes, and always recommending professional consultation for serious symptoms. The emergency classifier also runs before every response to catch critical situations immediately."

**"What's the business model?"**
> "For the hackathon we're focused on product-market fit. The natural path is freemium — core features free, premium tier for advanced family management, priority AI responses, and integration with health insurance providers. The Indian digital health market is projected to reach $10 billion by 2030."

**"What are you building next?"**
> "ABHA health ID integration to import existing government health records, Hindi and regional language support, wearable device sync, and a direct telemedicine layer connecting to verified doctors through the platform."

---

## 15.4 Demo Flow Summary

```
Time       Action                                    Feature Shown
────────   ───────────────────────────────────────   ─────────────────────────
0:00–1:00  Problem statement + product intro         Landing page / context
1:00–2:30  Type pre-seeded message → AI responds     RAG Chat ← WOW MOMENT
           Point to history references in response
           Point to structured action card
2:30–3:15  Click Generate Doctor Summary             PDF Generation
           PDF generates live → show preview
3:15–3:45  Click Find This Type of Doctor            Doctor Finder + Map
           Show doctor cards + map pins
3:45–4:15  Switch profile dropdown to Papa           Family Profiles
           Show instant context switch
           Switch back to demonstrate isolation
4:15–5:00  Dashboard overview + closing statement    Vision + Wrap
           End on chat screen
```

---

## 15.5 What NOT to Do During the Demo

- **Do not** navigate to unfinished screens or features not in this script
- **Do not** type messages live — use pre-prepared, tested messages only
- **Do not** show the onboarding flow — it wastes 90 seconds of demo time
- **Do not** show the health log form — describe it verbally, show the result
- **Do not** apologize for any loading time — fill it with narration
- **Do not** say "this doesn't work right now" — skip it and move on
- **Do not** end on a loading state — know exactly where every transition lands
- **Do not** exceed 5 minutes — judges stop paying attention after their time slot

---

*MedicFriend PRD v1.0 | Sections 11–15 of 15 | COMPLETE*
*Companion documents:*
*→ MedicFriend_PRD_Sections1-5.md*
*→ MedicFriend_PRD_Sections6-10.md*
*→ MedicFriend_PRD_Sections11-15.md*