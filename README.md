# 📚 Library & Learning Resource Agent

An **Agentic AI course project** — a fully functional intelligent digital librarian built with **Python, LangGraph, Google Gemini, LangChain, and Streamlit**.

The system acts as a personalized library assistant where the **student's USN is the unique identifier** connecting all data. It combines book searching, borrowing, fine calculation, personalized recommendations, fine waivers, librarian approval workflows, and audit logging into one unified, policy-aware agent.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🎓 **USN-based Login** | Students identify with their University Seat Number (e.g., `1KS22CS001`) |
| 📊 **Personalized Dashboard** | Profile, current loans, overdue books, CGPA, subjects, fine summary |
| 📚 **Smart Recommendations** | Books matched to academic subjects, interests, and borrowing history |
| 💰 **Fine Calculation** | First 10 overdue days are free; ₹2/day per book from day 11, capped at ₹200/book; accrual stops after a confirmed payment or approved waiver |
| 🗄️ **MongoDB Persistence** | Student login history, medical-waiver reviews, and payment claims are saved to MongoDB |
| 💳 **UPI Fine Payment** | Generate an exact-amount UPI QR for the current balance; librarian verification is required before reducing the balance |
| 🎫 **Waiver Policy Engine** | All four clauses (W1–W4) checked in priority order |
| 👩‍💼 **Librarian Dashboard** | Human-in-the-loop approval with Approve / Partial / Reject buttons |
| 📅 **Due-Date Reminders** | Librarians can review all active loan due dates and send in-app reminders for loans 30+ days overdue |
| 🔔 **Student Notifications** | Students can view persistent library notices and mark them as read |
| 📋 **Audit Log** | Every waiver decision persisted to `audit_log.json` |
| 🤖 **ReAct Agent** | Gemini + LangGraph multi-step reasoning, tool selection, and response generation |
| 💬 **Natural Language Chat** | Ask anything in plain English; agent plans and executes multi-step workflows |

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.10+
- A Google Gemini API key → [Get one free](https://aistudio.google.com/app/apikey)

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure API, database, and librarian credentials
```bash
copy .env.example .env
```
Edit `.env`:
```
GOOGLE_API_KEY=your_actual_gemini_api_key_here
MONGODB_URI=mongodb+srv://<username>:<password>@<cluster-host>/
MONGODB_DB=Library
UPI_ID=9110607686@ibl
LIBRARIAN_USERNAME=kletech
LIBRARIAN_PASSWORD=kletech@123
```

When MongoDB is available, student logins are recorded in the `library.student_list` collection. Medical waiver requests and librarian decisions are stored in `library.librarian`; UPI payment claims are stored in `library.fine_payments`.

On the login screen choose **Student**, enter a demo SRN such as `01FE22BCS001`, and select **LOGIN**. Demo student records have no password/DOB configured; student login is SRN-only. If MongoDB is offline the app still allows local demo sign-in and displays a warning, but login and account activity will not be persisted until the database is configured. Choose **Librarian** to sign in with `LIBRARIAN_USERNAME` and `LIBRARIAN_PASSWORD` (development defaults: `kletech` / `kletech@123`).

The **Fines & Pay** tab recalculates active overdue fines daily. Select **Generate QR for current fine** to display a UPI QR for the current outstanding amount; if the displayed fine changes, the visible QR refreshes with it. UPI QR scans do not provide payment confirmation to this app, so fine balances are reduced and daily accrual stops only after a librarian verifies the transaction reference in the payment review panel. Daily accrual also stops for affected loans after a waiver is approved. Configure Atlas network access and a least-privilege database user; never commit a real MongoDB URI or API key.

The librarian credentials above are development defaults. Override them using environment variables before deployment; due-date reminders are delivered in the student's in-app Notifications tab.

### 4. Run the app
```bash
streamlit run app.py
```

### 5. (Optional) Run tests
```bash
python -m pytest tests/ -v
```

### 6. (Optional) CLI interface
```bash
python main.py
```

---

## 🏗️ Project Structure

```
Library & Learning Resource Agent/
│
├── app.py                      # Streamlit web UI (main entry point)
├── main.py                     # Rich CLI entry point
├── agent.py                    # Root redirect → agent/agent.py
├── requirements.txt
├── .env.example
├── .env                        # Your API key (never committed)
│
├── agent/                      # Agentic AI layer
│   ├── __init__.py
│   ├── agent.py                # LangGraph ReAct agent + Gemini LLM
│   └── tools.py                # LangChain @tool wrappers (15 tools)
│
├── services/                   # Deterministic data services
│   ├── __init__.py
│   ├── library_service.py      # Student, loan, fine, and catalog operations
│   ├── billing.py              # Fine, balance-credit, and UPI intent calculations
│   └── mongo_service.py        # MongoDB login, approval, and payment persistence
│
├── data/                       # JSON data storage
│   ├── students.json           # 15 students with USN as primary key
│   ├── academics.json          # Per-USN CGPA, subjects, standing
│   ├── books.json              # 75-book catalog across 12+ disciplines
│   ├── transactions.json       # 36 borrowing transactions linked by USN
│   ├── fine_records.json       # Fine history per transaction
│   ├── policies.json           # Fine rates & waiver rules (W1–W4)
│   └── audit_log.json          # Persistent waiver decision log
│
├── memory/                     # Backward-compat shim
│   └── session_store.py        # Re-exports from services/library_service.py
│
├── tools/                      # Legacy tool files (kept for compatibility)
│   ├── __init__.py             # Re-exports from agent/tools.py
│   ├── recommendation.py
│   ├── fine_calculator.py
│   ├── waiver_checker.py
│   ├── librarian_approval.py
│   └── audit_logger.py
│
├── utils/
│   ├── date_utils.py           # Overdue day calculations
│   └── display.py              # Rich CLI formatters
│
├── tests/
│   ├── __init__.py
│   └── test_library.py         # 50+ tests across 12 test classes
│
└── .streamlit/
    └── config.toml             # Streamlit theme
```

---

## 📜 Fine & Waiver Policy

| Clause | Condition | Waiver % | Approval | Notes |
|--------|-----------|----------|----------|-------|
| **W1** | First-time offender | 100% | Auto | Highest priority |
| **W2** | Medical emergency | 100% | Librarian | Always requires human review |
| **W3** | Total fine < ₹50 | 50% | Auto | Minor fine goodwill gesture |
| **W4** | Good academic standing | 25% | Auto / Librarian | Librarian needed if waiver > ₹500 |

> **Fine formula**: the first 10 overdue days are free; starting on day 11, the fine is `₹2 per day`, capped at `₹200 per book`. Accrual stops after a confirmed payment or approved waiver for the affected loan.
> **Librarian threshold**: Any waiver amount > ₹500 is routed to librarian

---

## 👥 Demo Students

| USN | Name | Program | Scenario |
|-----|------|---------|----------|
| `1KS22CS001` | Aarav Sharma | B.Tech CS | Good standing, 2 overdue books, multiple fines |
| `1KS22CS002` | Priya Nair | B.Tech CS | **First-time offender** → W1 waiver (100%) |
| `1KS22MB001` | Basavant Patil | MBA | **Probation + Medical emergency** → W2 waiver |
| `1KS23PH001` | Rohit Verma | B.Sc Physics | **First-time borrower**, overdue book |
| `1KS22EC001` | Gagan Reddy | B.Tech Electronics | No current fines — clean record |
| `1KS23DS001` | Kavya Menon | M.Sc Data Science | Excellent CGPA 9.5, first-time offender |
| `1KS22ME001` | Suresh Kumar | B.Tech Mechanical | Good standing, active and overdue loans |
| `1KS22AI001` | Mohammed Rizwan | B.Tech AI & ML | AI/ML focus, overdue book |
| `1KS22CS015` | Rahul Gupta | B.Tech CS | **Academic probation**, multiple overdue |
| `1KS22MA001` | Karthik Rao | B.Sc Mathematics | High CGPA 9.1, clean history |

---

## 💬 Example Conversations

```
USN: 1KS22CS001

You: What books do I currently have borrowed?
Agent: You currently have 2 books borrowed:
  • Designing Data-Intensive Applications (T003) — ⚠️ Overdue since 24 Aug
  • The Pragmatic Programmer (T004) — ⚠️ Overdue since 3 Sep

You: How much is my fine?
Agent: Your outstanding fine breakdown:
  • B012 "Designing Data-Intensive Applications" — 36 chargeable days × ₹2 = ₹72.00
  • B015 "The Pragmatic Programmer" — 26 chargeable days × ₹2 = ₹52.00
  Total outstanding: ₹124.00

You: Can I get a waiver?
Agent: Checking your waiver eligibility...
  You qualify under Clause W4 (Good Academic Standing):
  • 25% waiver on ₹124.00 = ₹31.00 waived
  • Final fine due: ₹93.00
  ✅ Auto-approved (waiver below ₹500 threshold).
  Audit entry recorded: AL8F2A1C03.

---

USN: 1KS22MB001

You: I was hospitalised and could not return my books, please waive my fine.
Agent: Checking your fine...
  Outstanding fine: ₹430.00 (T007 + T008)
  Checking waiver eligibility for medical emergency...
  You qualify under Clause W2 (Medical Emergency Waiver):
  • 100% waiver on ₹430.00 — but this requires librarian approval.
  Routing to librarian...
  ✅ Librarian decision: APPROVED — Medical documentation noted.
  Final fine due: ₹0.00
  Audit entry recorded: ALBF91C2E7.
```

---

## 🏛️ Architecture

```
Student (USN)
    │
    ▼
Streamlit UI (app.py)
    │
    ├─── USN Login & Validation
    ├─── Dashboard (profile, loans, fines, subjects)
    ├─── Chat Interface
    ├─── Librarian Dashboard
    └─── Audit Log Viewer
             │
             ▼
    LibraryAgent (agent/agent.py)
         │
         ├─── Google Gemini 1.5 Flash (LLM)
         ├─── LangGraph create_react_agent
         ├─── 15 LangChain @tools (agent/tools.py)
         └─── Conversation History (session memory)
                  │
                  ▼
    Services Layer (services/library_service.py)
         │
         ├─── get_student_by_usn()
         ├─── get_academic_details()
         ├─── get_current_loans() / get_overdue_books()
         ├─── calculate_fine()          ← deterministic formula
         ├─── recommend_books()         ← scored ranking engine
         ├─── check_waiver_eligibility() ← W1→W2→W3→W4 priority
         ├─── request_librarian_approval() ← human-in-the-loop
         └─── log_audit_entry()         ← persistent JSON write
                  │
                  ▼
    JSON Data Layer (data/)
         ├─── students.json
         ├─── academics.json
         ├─── books.json (75 books)
         ├─── transactions.json
         ├─── fine_records.json
         ├─── policies.json
         └─── audit_log.json  ← grows at runtime
```

### Agent Reasoning Flow

```
Natural Language Request
        │
        ▼ Gemini understands intent
        │
        ▼ Plan multi-step tool calls
        │
    ┌───┴────────────────────────────────────────┐
    │  Tool 1: e.g., calculate_fine_tool(usn)    │
    │  Tool 2: check_waiver_eligibility_tool(usn)│
    │  Tool 3: request_librarian_approval_tool() │ (if needed)
    │  Tool 4: log_audit_entry_tool()            │ (always)
    └───┬────────────────────────────────────────┘
        │
        ▼ Gemini synthesises all results
        │
        ▼ Clean, personalised response (no chain-of-thought exposed)
```

---

## 🔧 Technology Stack

| Component | Technology |
|-----------|-----------|
| **LLM** | Google Gemini 1.5 Flash |
| **Agent Framework** | LangGraph `create_react_agent` (ReAct pattern) |
| **Tool Binding** | LangChain `@tool` decorator |
| **Web UI** | Streamlit |
| **CLI** | Python `rich` library |
| **Data Storage** | JSON files (no database required) |
| **Testing** | pytest |

---

## 🧪 Running Tests

```bash
# All tests
python -m pytest tests/ -v

# Specific class
python -m pytest tests/test_library.py::TestWaiverPolicy -v

# With coverage
python -m pytest tests/ --tb=short -q
```

---

## 📁 Data Files Documentation

### `students.json`
Key: USN. Fields: name, email, department, program, year, semester, cgpa, academic_standing, library_membership, interests, borrowed_history, current_loans, total_fines_paid, first_time_offender.

### `academics.json`
Key: USN. Fields: cgpa, academic_standing, semester, subjects, attendance_pct, backlogs, rank_in_class.

### `books.json`
Key: book_id. Fields: isbn, title, author, category, subject, genre, tags, difficulty, total_copies, available_copies, description.

### `transactions.json`
Key: transaction_id. Fields: usn, book_id, borrow_date, due_date, return_date, status, renewal_count, fine_generated, fine_paid.

### `fine_records.json`
Array. Fields: fine_id, usn, transaction_id, amount, reason, date, payment_status.

### `policies.json`
Fine rates (₹2/day per book after the 10-day grace period, ₹200 cap), waiver_rules (W1–W4), librarian_approval_threshold (₹500).

### `audit_log.json`
Array. Grows at runtime. Fields: log_id, timestamp, usn, student_name, fine_amount, waiver_amount, amount_after_waiver, policy_clause, decision, librarian_approval_required, librarian_approval_status, notes.
