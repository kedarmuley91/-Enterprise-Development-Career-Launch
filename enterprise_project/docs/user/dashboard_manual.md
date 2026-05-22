# AuraFit User Interface Manual

This manual explains how to interact with the glassmorphic enterprise dashboard.

## 🔑 Accessing the System
1. Open your browser and navigate to `http://localhost:8000/`.
2. Enter your credentials on the Sign In panel:
   - **Admin Username**: `admin@aurafit.ai`
   - **Admin Password**: `adminpassword123`
3. Click **Access Workspace**.

---

## 🧭 Navigating the Tabs

### 1. Performance Summary (Dashboard)
- View total database metrics (registered members, workouts count, calories).
- **AI Calorie Optimization Chart**: Interactive chart illustrating actual calories burned vs. AI predictive targets.
- **AI Recommendation Deck**: Live insights block rendering exercise recommendations.

### 2. User Base Management (User Base)
- View lists of registered members, their email coordinates, assigned roles, and active flags.
- **Invite Member**: Click to open a modal, fill in names, emails, and credentials, then submit to insert them into the database instantly.

### 3. Platform Telemetry Parameters (Settings)
- Interactive setting toggle switches:
  - Security options (Multi-Factor, Key rotation, strict IPs).
  - Billing integrations (Auto-renew subscription, Relay PDF invoices).
  - Notifications dispatch (Email, SMS gateway, Slack webhooks).
- Clicking any toggle updates database records instantly; settings persist across page reloads.

### 4. Gemini AI Engine Console (AI Chat Console)
- Ask custom questions, request fitness plan outlines, or query chatbot logs in the messaging field.
