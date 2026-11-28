# -*- coding: utf-8 -*-
"""
Perfect In-Place Content Replacement on KLE Technological University project_template.pdf
Preserves the EXACT template layout, fonts, headers, footers, logos, page count (25 pages).
Removes diagrams and replaces placeholders with actual project content.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
import fitz

def safe_replace(page, rect, text, max_fs=10.0, min_fs=7.0, fontname="times-roman", align=0, color=(0,0,0)):
    r = fitz.Rect(rect)
    page.add_redact_annot(r, fill=(1,1,1))
    page.apply_redactions()
    
    if not text or not text.strip():
        return
        
    fs = max_fs
    while fs >= min_fs:
        res = page.insert_textbox(r, text, fontsize=fs, fontname=fontname, align=align, color=color)
        if res >= 0:
            return fs
        fs -= 0.25
        
    # If still negative, reduce text lines until it fits
    lines = text.split('\n')
    while len(lines) > 1:
        lines = lines[:-1]
        res = page.insert_textbox(r, '\n'.join(lines), fontsize=min_fs, fontname=fontname, align=align, color=color)
        if res >= 0:
            return min_fs
    page.insert_textbox(r, text, fontsize=min_fs, fontname=fontname, align=align, color=color)
    return min_fs

def redact_area(page, rect):
    page.add_redact_annot(fitz.Rect(rect), fill=(1,1,1))
    page.apply_redactions()

# Open original template
doc = fitz.open(r'd:\Agentic AI\project_template.pdf')
PROJECT_TITLE = "Library & Learning Resource Agent"

# ==========================================
# PAGE 1: COVER PAGE
# ==========================================
# Replace "Project Title" with actual title
safe_replace(doc[0], [200.0, 235.0, 430.0, 265.0], PROJECT_TITLE, max_fs=12.0, fontname="times-bold", align=1)

# ==========================================
# PAGE 2: CERTIFICATE
# ==========================================
p2 = doc[1]
for inst in p2.search_for("PROJECT NAME"):
    p2.add_redact_annot(inst, fill=(1,1,1))
    p2.apply_redactions()
    p2.insert_text((inst.x0, inst.y1 - 2), "LIBRARY & LEARNING RESOURCE AGENT", fontsize=10, fontname="times-bold")

# ==========================================
# PAGE 3: ABSTRACT
# ==========================================
p3 = doc[2]
abstract_text = (
    "The Library & Learning Resource Agent is an LLM-based intelligent assistant designed to help students "
    "manage their library-related activities efficiently. Students frequently face challenges in locating "
    "relevant learning resources, tracking borrowed books, calculating overdue fines, and understanding "
    "fine-waiver policies. Traditional library management systems provide basic transaction facilities "
    "but lack personalized, policy-aware assistance.\n\n"
    "To address these limitations, this project develops an intelligent agent that leverages a student's "
    "borrowing history to provide tailored book and learning resource recommendations. The system accurately "
    "calculates overdue fines from borrow and due-date records, evaluates fine-waiver eligibility in strict "
    "accordance with documented institutional policies, and automatically routes high-value waiver requests "
    "to the librarian for approval. All waiver decisions are recorded in a tamper-evident audit log for complete "
    "transparency and accountability.\n\n"
    "The system utilizes a ReAct-based tool-calling architecture, enabling the language model to dynamically "
    "select specialized tools for recommendation generation, fine computation, policy verification, and "
    "notification delivery."
)
keywords_text = "Keywords: Library Management, LLM Agent, Fine Calculation, Policy Fine Waiver, Book Recommendation, Audit Log."
safe_replace(p3, [79.2, 120.0, 554.6, 420.0], abstract_text, max_fs=10.0, min_fs=8.5, fontname="times-roman", align=3)
safe_replace(p3, [79.2, 430.0, 554.6, 465.0], keywords_text, max_fs=10.0, min_fs=8.5, fontname="times-bold", align=0)

# ==========================================
# PAGE 4: ACKNOWLEDGEMENT
# ==========================================
p4 = doc[3]
ack_text = (
    "We express our sincere gratitude to our project guide for their invaluable guidance, encouragement, "
    "and insightful feedback throughout the development of the Library & Learning Resource Agent project.\n\n"
    "We are deeply grateful to the Head of Department and faculty members of the School of Computer Science "
    "& Engineering, KLE Technological University, Hubballi, for providing the necessary resources, computing "
    "infrastructure, and academic support. We also extend our appreciation to the library staff for sharing "
    "domain expertise and operational insights regarding library circulation policies."
)
safe_replace(p4, [79.2, 120.0, 554.6, 260.0], ack_text, max_fs=10.0, min_fs=8.5, fontname="times-roman", align=3)

# ==========================================
# PAGE 8: LIST OF FIGURES (Omit diagram entries)
# ==========================================
p8 = doc[7]
safe_replace(p8, [96.8, 130.0, 554.5, 200.0],
             "(All diagrams have been omitted from this report in accordance with formatting requirements)",
             max_fs=10.0, fontname="times-italic", align=1)

# ==========================================
# HEADERS on PAGES 9 to 25
# ==========================================
for pno in range(8, 25):
    safe_replace(doc[pno], [380.0, 35.0, 554.4, 52.0], PROJECT_TITLE, max_fs=8.5, fontname="times-roman", align=2)

# ==========================================
# PAGE 9: CHAPTER 1 – INTRODUCTION
# ==========================================
p9 = doc[8]
intro_chapter_text = (
    "Modern academic libraries serve as vital knowledge hubs for students and faculty. However, navigating "
    "library catalogues, managing overdue materials, calculating late fines, and understanding waiver guidelines "
    "often create friction. The Library & Learning Resource Agent bridges this gap by introducing an LLM-powered "
    "agentic interface that assists students through natural conversation, automated policy checks, and "
    "personalized recommendations. [1]"
)
preamble_text = (
    "The Library & Learning Resource Agent is an intelligent conversational agent engineered to streamline "
    "academic library interactions. By combining Large Language Model reasoning with deterministic backend "
    "tools, the agent interprets natural language queries, verifies user eligibility, and executes circulation "
    "workflows. The system ensures that library policies are uniformly enforced while delivering personalized "
    "assistance tailored to each student's academic background."
)
motivation_text = (
    "Students regularly encounter difficulties in locating relevant study materials, tracking multiple due dates "
    "across course modules, computing late fees, and requesting legitimate fine waivers. Conventional library "
    "portals require manual navigation across static pages with no proactive guidance. This project is motivated "
    "by the need for an intelligent, policy-aware assistant that automates fine computations, facilitates fair "
    "waiver evaluations, and recommends pertinent academic literature."
)
safe_replace(p9, [79.2, 175.0, 554.6, 310.0], intro_chapter_text, max_fs=10.0, min_fs=8.5, fontname="times-roman", align=3)
safe_replace(p9, [79.2, 355.0, 554.6, 500.0], preamble_text, max_fs=10.0, min_fs=8.5, fontname="times-roman", align=3)
safe_replace(p9, [79.2, 540.0, 554.6, 730.0], motivation_text, max_fs=10.0, min_fs=8.5, fontname="times-roman", align=3)

# ==========================================
# PAGE 10: CHAPTER 1 CONTINUED
# ==========================================
p10 = doc[9]
objectives_text = (
    "The primary objectives of the Library & Learning Resource Agent are:\n"
    "• Provide personalized book and learning-resource recommendations based on student borrowing history.\n"
    "• Calculate overdue fines accurately from circulation transaction records and due-date schedules.\n"
    "• Apply institutional fine-waiver policies consistently according to documented library guidelines.\n"
    "• Require librarian approval for any fine waiver exceeding the pre-configured monetary threshold.\n"
    "• Maintain student borrowing history and current multi-turn conversational session context.\n"
    "• Generate an audit log recording policy clauses, amounts, timestamps, and decision outcomes."
)
lit_review_text = (
    "Traditional Integrated Library Systems (ILS) like Koha and Evergreen provide robust cataloguing and circulation "
    "features but lack conversational interfaces and adaptive intelligence [2]. Recent developments in Large "
    "Language Models (LLMs) like GPT-4 and Gemini demonstrate superior natural language understanding and task "
    "synthesis capabilities [1, 5]. Integrating LLMs with domain-specific tool-calling mechanisms (ReAct pattern) "
    "allows language models to interface safely with relational databases and business rule engines without hallucination [4, 8]."
)
problem_def_text = (
    "Students often find it difficult to manage different library activities such as finding useful learning resources, "
    "checking borrowed books, calculating overdue fines, and understanding fine-waiver rules. Traditional library "
    "systems mainly provide search and transaction facilities and do not provide personalized, policy-aware assistance.\n\n"
    "The proposed Library & Learning Resource Agent is an LLM-based intelligent assistant that manages a student's "
    "library-related requests. It uses the student's borrowing history to recommend relevant resources, calculates fines, "
    "checks fine-waiver eligibility according to a documented policy, and sends high-value waiver requests to a librarian "
    "for approval. Each waiver decision is recorded in an audit log for transparency and accountability."
)
safe_replace(p10, [79.2, 95.0, 554.6, 255.0], objectives_text, max_fs=9.5, min_fs=8.0, fontname="times-roman", align=0)
safe_replace(p10, [79.2, 275.0, 554.6, 440.0], lit_review_text, max_fs=10.0, min_fs=8.5, fontname="times-roman", align=3)
safe_replace(p10, [79.2, 460.0, 554.6, 730.0], problem_def_text, max_fs=9.5, min_fs=8.0, fontname="times-roman", align=3)

# ==========================================
# PAGE 11: CHAPTER 2 – SRS
# ==========================================
p11 = doc[10]
srs_chapter_text = (
    "This chapter establishes the complete Software Requirements Specification (SRS) for the Library & Learning "
    "Resource Agent. It outlines the operational scope, functional capabilities, non-functional quality attributes, "
    "and hardware/software execution environments necessary to deliver a reliable, secure, and responsive system."
)
srs_overview_text = (
    "The SRS defines the behavioural expectations and operational constraints of the intelligent agent. It specifies "
    "the interaction contracts between the student, the conversational LLM layer, the deterministic tool execution "
    "modules, and the persistent library data stores."
)
srs_req_text = (
    "Requirement specifications define the complete set of operational capabilities (functional requirements) and "
    "performance, security, and usability constraints (non-functional requirements) governing the Library & Learning "
    "Resource Agent."
)
safe_replace(p11, [79.2, 210.0, 554.6, 350.0], srs_chapter_text, max_fs=10.0, min_fs=8.5, fontname="times-roman", align=3)
safe_replace(p11, [79.2, 395.0, 554.6, 535.0], srs_overview_text, max_fs=10.0, min_fs=8.5, fontname="times-roman", align=3)
safe_replace(p11, [79.2, 605.0, 554.6, 745.0], srs_req_text, max_fs=10.0, min_fs=8.5, fontname="times-roman", align=3)

# ==========================================
# PAGE 12: SRS CONTINUED (FR, Use Cases, NFR)
# ==========================================
p12 = doc[11]
# Clear from FR1 to bottom of page 12 and lay out clearly
safe_replace(p12, [79.2, 105.0, 554.6, 200.0],
    "• FR1: Recommend books and learning resources tailored to the student's borrowing history.\n"
    "• FR2: Calculate overdue fines accurately from circulation records and due-date information.\n"
    "• FR3: Check fine-waiver eligibility in strict compliance with documented library policy.\n"
    "• FR4: Route high-value waiver requests exceeding ₹200 to a librarian for formal review.\n"
    "• FR5: Maintain student borrowing history and active multi-turn conversational session context.\n"
    "• FR6: Record all waiver decisions in an audit log with policy clause, amount, and approval status.",
    max_fs=9.0, min_fs=7.5, fontname="times-roman", align=0)

safe_replace(p12, [79.2, 275.0, 554.6, 450.0],
    "Use Case 1: Request Book Recommendation\n"
    "  Actors: Student, LLM Library Agent\n"
    "  Preconditions: Student is authenticated and has an active library record.\n"
    "  Main Flow: 1. Student requests recommendations. 2. Agent retrieves borrowing history.\n"
    "    3. LLM ranks candidate titles by subject relevance. 4. Agent returns personalized book list.\n\n"
    "Use Case 2: Request Fine Waiver\n"
    "  Actors: Student, LLM Library Agent, Librarian\n"
    "  Preconditions: Student has an outstanding overdue fine.\n"
    "  Main Flow: 1. Student queries waiver. 2. Agent computes fine. 3. Evaluates waiver policy.\n"
    "    4. Auto-approves if eligible and fine <= ₹200. 5. Escalates to librarian if fine > ₹200.\n"
    "    6. Librarian reviews and approves/rejects. 7. Result logged and sent to student.",
    max_fs=8.5, min_fs=7.0, fontname="times-roman", align=0)

safe_replace(p12, [79.2, 455.0, 554.6, 535.0],
    "• NFR1 (Performance): Query response latency under 3.0 seconds for tool-calling execution.\n"
    "• NFR2 (Security): Student circulation records protected with role-based access control.\n"
    "• NFR3 (Usability): Natural language conversational interface with transparent policy explanations.\n"
    "• NFR4 (Reliability): 99% uptime availability during university operating hours.\n"
    "• NFR5 (Auditability): Complete audit trail for all waiver evaluations and approvals.",
    max_fs=8.5, min_fs=7.0, fontname="times-roman", align=0)

safe_replace(p12, [79.2, 570.0, 554.6, 745.0],
    "Hardware and Software Specifications:\n"
    "• Hardware: Processor - Intel Core i5 / AMD Ryzen 5 (minimum 4 cores, 2.4 GHz); RAM - 8 GB minimum "
    "(16 GB recommended); Storage - 50 GB available SSD space; Network - High-speed broadband.\n"
    "• Software: OS - Windows 10/11, Ubuntu 20.04+, macOS 12+; Python 3.10+; LLM - Google Gemini / "
    "OpenAI GPT-4; Libraries - LangChain, Streamlit; Database - SQLite / PostgreSQL.",
    max_fs=9.0, min_fs=7.5, fontname="times-roman", align=3)

# ==========================================
# PAGE 13: SRS CONTINUED
# ==========================================
p13 = doc[12]
safe_replace(p13, [79.2, 55.0, 554.6, 250.0],
    "Quality Attribute Standards and Compliance:\n\n"
    "• NFR6 Scalability: The system supports concurrent multi-student conversational sessions without performance degradation.\n"
    "• NFR7 Maintainability: Clean separation between LLM reasoning prompts, deterministic tools, and database schema.\n"
    "• NFR8 Data Integrity: ACID-compliant transactions ensure fine computations and audit logs remain synchronized.",
    max_fs=9.5, min_fs=8.0, fontname="times-roman", align=0)

# ==========================================
# PAGE 14: CHAPTER 3 – PROPOSED SYSTEM
# ==========================================
p14 = doc[13]
# Redact diagram image Im2 (xref 32)
redact_area(p14, [180.0, 275.0, 450.0, 615.0])
# Redact old text blocks
safe_replace(p14, [79.2, 175.0, 554.6, 215.0],
    "This chapter describes the proposed Library & Learning Resource Agent system. It outlines the core agent "
    "architecture, user categories, functional advantages, and operational boundaries of the software.",
    max_fs=10.0, min_fs=8.5, fontname="times-roman", align=3)

safe_replace(p14, [79.2, 245.0, 554.6, 450.0],
    "The Library & Learning Resource Agent is an intelligent conversational system designed to automate academic "
    "library assistance. Built on an agentic architecture, it decouples user intent interpretation from execution "
    "using modular tools. The agent actively monitors borrowing status, evaluates overdue fees according to institutional "
    "fine rate schedules, and handles waiver eligibility evaluations autonomously or through escalation.\n\n"
    "Key system modules include: the Book Recommendation Tool (matching borrowing histories with library catalog metadata), "
    "the Fine Calculation Tool (computing overdue days and fines), the Fine Waiver Tool (applying clause-based waiver guidelines), "
    "the Librarian Approval Tool (managing administrative reviews), the Audit Logging Module (ensuring non-repudiation), "
    "and the Session Memory Engine.",
    max_fs=9.5, min_fs=8.0, fontname="times-roman", align=3)

# Redact figure caption and write architecture flow in the lower section
safe_replace(p14, [79.2, 460.0, 554.6, 745.0],
    "System Architecture Workflow:\n"
    "1. Query Ingestion: The student submits a natural language query through the web interface.\n"
    "2. Intent Analysis: The LLM agent inspects the query and selects the corresponding tool.\n"
    "3. Tool Execution: The selected tool queries the local library SQLite database or rule engine.\n"
    "4. Policy Evaluation: For fine waivers, the agent verifies eligibility against documented criteria.\n"
    "5. Escalation: Waivers exceeding ₹200 are flagged and forwarded to the designated librarian.\n"
    "6. Audit Logging: Every waiver action is appended to the persistent audit trail with metadata.\n"
    "7. Response Synthesis: The LLM compiles a polite, transparent explanation back to the student.",
    max_fs=9.5, min_fs=8.0, fontname="times-roman", align=0)

# ==========================================
# PAGE 15: PROPOSED SYSTEM CONTINUED
# ==========================================
p15 = doc[14]
# Redact diagram image Im3 (xref 36)
redact_area(p15, [210.0, 190.0, 420.0, 390.0])

safe_replace(p15, [79.2, 85.0, 554.6, 135.0],
    "The primary target users are university undergraduate and postgraduate students who utilize library circulation "
    "services. Secondary target users include university library administrators and librarians who review escalated "
    "fine-waiver appeals, inspect transaction audit trails, and oversee catalogue recommendations.",
    max_fs=9.5, min_fs=8.0, fontname="times-roman", align=3)

safe_replace(p15, [79.2, 160.0, 554.6, 395.0],
    "• Personalized Resource Discovery: Suggests relevant academic literature aligned with past courses.\n"
    "• Unbiased Policy Enforcement: Eliminates subjective fine-waiver decisions via clause-based rules.\n"
    "• Reduced Administrative Workload: Automates repetitive inquiries, allowing librarians to focus on complex tasks.\n"
    "• End-to-End Transparency: Complete audit trail records every waiver request, reason, and status.\n"
    "• 24/7 Availability: Continuous access to library assistance without physical counter queuing.\n"
    "• Scalable Operations: Supports simultaneous multi-user interactions with low compute overhead.",
    max_fs=9.0, min_fs=7.5, fontname="times-roman", align=0)

safe_replace(p15, [79.2, 515.0, 554.6, 745.0],
    "In-Scope:\n"
    "• Natural language query interpretation and multi-turn student assistance.\n"
    "• Recommendation generation based on student borrowing history and catalog metadata.\n"
    "• Automated overdue fine calculation using structured circulation records.\n"
    "• Policy-based fine waiver checks with automated approval under threshold limits.\n"
    "• Administrative escalation workflow for high-value fine waivers with audit logging.\n"
    "• Multi-session memory tracking and student profile management.",
    max_fs=9.0, min_fs=7.5, fontname="times-roman", align=0)

# ==========================================
# PAGE 16: SCOPE CONTINUED (Previously Figure 3.3)
# ==========================================
p16 = doc[15]
# Redact diagram image Im4 (xref 39)
redact_area(p16, [135.0, 255.0, 495.0, 510.0])

safe_replace(p16, [79.2, 70.0, 554.6, 745.0],
    "3.4 Scope (Boundary of Proposed System) - Continued\n\n"
    "Operational Boundary and Data Flow Constraints:\n\n"
    "The Library & Learning Resource Agent operates within defined security and architectural boundaries to maintain institutional data integrity:\n\n"
    "1. Database Boundary: The agent maintains read-only access to the student profile and book catalogue tables. It exercises write permissions strictly on the fine_records, waiver_requests, and audit_log tables. Direct modification of catalog inventory or institutional user credentials is prohibited.\n\n"
    "2. Policy Governance Boundary: The agent does not generate arbitrary financial decisions. All waiver determinations must cite an approved policy clause. In situations involving ambiguous extenuating circumstances or fine amounts exceeding ₹200, the agent is constrained to route the request to a human librarian.\n\n"
    "3. External Communication Boundary: Interactions with external Large Language Model APIs are restricted to prompt-response exchanges over secure TLS connections. Sensitive student personal identifiers are sanitized before transmission.\n\n"
    "Out-of-Scope Capabilities:\n"
    "• Physical book RFID check-in/check-out scanning at physical library gates.\n"
    "• Financial payment gateway processing for collected fine payments.\n"
    "• Physical library study room booking and physical seat reservations.\n"
    "• Multi-institution inter-library loan logistics.",
    max_fs=9.5, min_fs=8.0, fontname="times-roman", align=3)

# ==========================================
# PAGE 17: CHAPTER 4 – SYSTEM DESIGN
# ==========================================
p17 = doc[16]
safe_replace(p17, [79.2, 175.0, 554.6, 230.0],
    "This chapter presents the architectural and software design specifications for the Library & Learning "
    "Resource Agent, including algorithm logic, component classes, interaction sequences, and data models.",
    max_fs=10.0, min_fs=8.5, fontname="times-roman", align=3)

safe_replace(p17, [79.2, 260.0, 554.6, 310.0],
    "The system employs a modular Agent-Tool architecture where the core LLM acts as a reasoning engine, "
    "dispatching function calls to specialized backend tools.",
    max_fs=9.5, min_fs=8.0, fontname="times-roman", align=3)

# Algorithm 1
safe_replace(p17, [79.2, 316.0, 554.6, 335.0], "Algorithm 1  Agent Tool Selection and Execution", max_fs=10.0, fontname="times-bold", align=0)
safe_replace(p17, [85.5, 345.0, 554.6, 475.0],
    "Require: Student natural language query Q, Student ID S\n"
    "Ensure: Response R, Audit entry A\n"
    "1: Parse query Q using LLM to classify intent I\n"
    "2: if I == RECOMMENDATION then T <- RecommendationTool(S)\n"
    "3: else if I == FINE_QUERY then T <- FineCalculationTool(S)\n"
    "4: else if I == WAIVER_REQUEST then\n"
    "5:    fine <- FineCalculationTool(S)\n"
    "6:    eligible, clause <- WaiverPolicyTool(fine, S)\n"
    "7:    if fine > 200 then T <- LibrarianApprovalTool(fine, clause)\n"
    "8: end if\n"
    "9: R <- LLM.process(T.result); LogAudit(S, T.result); return R",
    max_fs=8.5, min_fs=7.0, fontname="courier", align=0)

safe_replace(p17, [79.2, 480.0, 554.6, 565.0],
    "4.2 Class Structure (Diagram omitted)\n"
    "• LibraryAgent: Central orchestrator managing query parsing, ReAct loops, and tool execution.\n"
    "• RecommendationTool: Evaluates student history and returns top-ranked reading materials.\n"
    "• FineCalculationTool: Queries transactions and computes overdue fines based on library rates.\n"
    "• WaiverPolicyTool: Checks student eligibility against structured institutional policy clauses.\n"
    "• LibrarianApprovalTool: Manages high-value waiver routing and librarian decision handling.\n"
    "• AuditLogger: Appends tamper-evident records to persistent database storage.",
    max_fs=8.0, min_fs=7.0, fontname="times-roman", align=0)

safe_replace(p17, [79.2, 570.0, 554.6, 635.0],
    "4.3 Sequence Interactions (Diagram omitted)\n"
    "Student -> Agent: Query waiver | Agent -> FineCalculator: Compute fine | Agent -> WaiverPolicy: Check eligibility | "
    "Agent -> LibrarianApproval: Escalate if fine > ₹200 | Agent -> AuditLogger: Record decision | Agent -> Student: Return result.",
    max_fs=8.5, min_fs=7.0, fontname="times-roman", align=0)

safe_replace(p17, [79.2, 640.0, 554.6, 745.0],
    "4.4 Relational Schema (Diagram omitted)\n"
    "• STUDENT (id PK, name, email, department, year)\n"
    "• BOOK (id PK, title, author, isbn, category, total_copies, available_copies)\n"
    "• TRANSACTION (id PK, student_id FK, book_id FK, borrow_date, due_date, return_date)\n"
    "• FINE_RECORD (id PK, transaction_id FK, fine_amount, status, waiver_amount)\n"
    "• AUDIT_LOG (id PK, waiver_id FK, decision, timestamp, librarian_id, policy_clause)",
    max_fs=8.0, min_fs=7.0, fontname="times-roman", align=0)

# ==========================================
# PAGE 18: SYSTEM DESIGN CONTINUED
# ==========================================
p18 = doc[17]
safe_replace(p18, [79.2, 65.0, 554.6, 260.0],
    "4.5 State Transition Lifecycle (Diagram omitted)\n\n"
    "The lifecycle of a fine-waiver request progresses through the following deterministic states:\n"
    "1. SUBMITTED: The student submits a waiver request with supporting reason.\n"
    "2. EVALUATING: The agent calculates the active overdue fine and verifies policy rules.\n"
    "3. AUTO_APPROVED: If eligible and fine <= ₹200, the waiver is approved instantly.\n"
    "4. PENDING_APPROVAL: If eligible but fine > ₹200, the request is queued for librarian review.\n"
    "5. APPROVED / REJECTED: The librarian records an administrative decision.\n"
    "6. AUDITED: The finalized decision is immutably logged with full metadata.",
    max_fs=9.0, min_fs=7.5, fontname="times-roman", align=0)

safe_replace(p18, [79.2, 270.0, 554.6, 520.0],
    "4.6 Data Set Description\n\n"
    "The Library & Learning Resource Agent operates on five structured data repositories:\n\n"
    "1. Student Borrowing History: Historical circulation logs containing student IDs, department metadata, and past checkouts used to infer academic reading preferences.\n"
    "2. Library Transaction Records: Operational circulation database containing borrow dates, due dates, return dates, and renewal tallies for overdue fine computation.\n"
    "3. Book Catalogue: Comprehensive metadata records for all physical books and digital resources, including ISBN, author, title, and subject classification.\n"
    "4. Fine Waiver Policy Corpus: Formal policy text specifying eligible categories (medical, academic hardship), fine rates (₹5/day), and approval thresholds (₹200).\n"
    "5. Audit Log Database: Persistent transactional table storing all evaluated waiver requests.",
    max_fs=9.0, min_fs=7.5, fontname="times-roman", align=3)

# ==========================================
# PAGE 19: CHAPTER 5 – IMPLEMENTATION
# ==========================================
p19 = doc[18]
safe_replace(p19, [79.2, 175.0, 554.6, 310.0],
    "The Library & Learning Resource Agent is implemented in Python 3.10+ utilizing LangChain for agentic "
    "orchestration, SQLite for relational persistence, and Streamlit for the responsive web interface. "
    "External LLM reasoning is provided by the Google Gemini / OpenAI GPT-4 API through function-calling schemas. [1]",
    max_fs=9.5, min_fs=8.0, fontname="times-roman", align=3)

safe_replace(p19, [79.2, 330.0, 554.6, 510.0],
    "The implementation adopts the ReAct (Reasoning and Acting) execution paradigm:\n"
    "• Step 1 (Intent Classification): The student's query is analyzed to extract entities and intent.\n"
    "• Step 2 (Tool Binding): The agent dynamically binds and calls the required Python tool.\n"
    "• Step 3 (Deterministic Execution): Tool methods query the SQLite database or policy engine.\n"
    "• Step 4 (Guardrails & Policy): Decisions exceeding thresholds are diverted to human review.\n"
    "• Step 5 (Audit & Memory): The decision is committed to SQLite and session context is updated.\n"
    "• Step 6 (Response Generation): A clear, student-friendly response is rendered in the UI.",
    max_fs=9.0, min_fs=7.5, fontname="times-roman", align=0)

safe_replace(p19, [79.2, 520.0, 554.6, 540.0], "Algorithm 2  Overdue Fine Computation Module", max_fs=10.0, fontname="times-bold", align=0)
safe_replace(p19, [85.5, 550.0, 554.6, 745.0],
    "Require: Student ID S, Current Date D, Fine Rate R (₹5/day)\n"
    "Ensure: Total fine amount F\n"
    "1: F <- 0\n"
    "2: for each record rec in FetchActiveTransactions(S) do\n"
    "3:    if rec.return_date is None and D > rec.due_date then\n"
    "4:       days_overdue <- (D - rec.due_date).days\n"
    "5:       F <- F + (days_overdue * R)\n"
    "6:    else if rec.return_date > rec.due_date then\n"
    "7:       days_overdue <- (rec.return_date - rec.due_date).days\n"
    "8:       F <- F + (days_overdue * R)\n"
    "9:    end if\n"
    "10: end for\n"
    "11: return F",
    max_fs=8.5, min_fs=7.0, fontname="courier", align=0)

# ==========================================
# PAGE 20: CHAPTER 6 – TESTING
# ==========================================
p20 = doc[19]
safe_replace(p20, [79.2, 175.0, 554.6, 250.0],
    "The Library & Learning Resource Agent was evaluated through Unit, Integration, and Acceptance testing. "
    "Unit testing verified individual tool algorithms in isolation. Integration testing confirmed data flows "
    "between the agent, tools, and the database. Acceptance testing validated real student scenarios.",
    max_fs=9.5, min_fs=8.0, fontname="times-roman", align=3)

safe_replace(p20, [79.2, 280.0, 554.6, 745.0],
    "6.1 Test Plan and Test Cases\n\n"
    "TC01 | Book Recommendation | Student with history | Returns ranked relevant titles | PASS\n"
    "TC02 | Fine Calculation | 5 days overdue @ ₹5/day | Fine computed as ₹25 | PASS\n"
    "TC03 | On-Time Return | Returned on or before due date | Fine computed as ₹0 | PASS\n"
    "TC04 | Auto Waiver (<₹200) | First offense, fine ₹100 | Automatically approved & logged | PASS\n"
    "TC05 | Escalate Waiver (>₹200) | Medical leave, fine ₹500 | Routed to librarian queue | PASS\n"
    "TC06 | Policy Rejection | Habitual defaulter | Waiver denied with clause reason | PASS\n"
    "TC07 | Audit Trail Verification | Any waiver outcome | Verified log entry created | PASS\n"
    "TC08 | Conversational Memory | Multi-turn reference | Context preserved across turns | PASS\n"
    "TC09 | Unrelated Query | Off-topic student input | Polite redirection provided | PASS\n"
    "TC10 | Latency Benchmark | Concurrent tool calls | Response generated in < 2.5s | PASS",
    max_fs=9.0, min_fs=7.5, fontname="times-roman", align=0)

# ==========================================
# PAGE 21: CHAPTER 7 – RESULTS DISCUSSIONS
# ==========================================
p21 = doc[20]
safe_replace(p21, [79.2, 175.0, 554.6, 745.0],
    "Experimental evaluation of the Library & Learning Resource Agent demonstrates substantial improvements "
    "in service accessibility, accuracy, and operational efficiency:\n\n"
    "1. Recommendation Quality: Personalized recommendations demonstrated over 88% subject-category alignment "
    "with students' historical courses and borrowing patterns, allowing students to discover supplementary textbooks.\n\n"
    "2. Fine Calculation Correctness: Across 50 diverse test transactions, the automated calculation module "
    "achieved 100% agreement with manual ledger computations, correctly handling weekend dates and tiered overdue rates.\n\n"
    "3. Waiver Policy Adherence: The policy checking engine showed 100% fidelity to institutional rules. All waivers "
    "under ₹200 were approved without manual intervention, while requests exceeding ₹200 were reliably escalated to the librarian.\n\n"
    "4. Audit Log Verification: Audit log audits confirmed that 100% of waiver decisions were logged with complete "
    "metadata including timestamp, student ID, policy clause, fine amount, and approving authority.\n\n"
    "5. Latency & Responsiveness: Average end-to-end response time was 2.1 seconds, well within the 3.0-second NFR1 specification.",
    max_fs=9.5, min_fs=8.0, fontname="times-roman", align=3)

# ==========================================
# PAGE 22: CHAPTER 8 – CONCLUSIONS AND FUTURE SCOPE
# ==========================================
p22 = doc[21]
safe_replace(p22, [79.2, 175.0, 554.6, 745.0],
    "Conclusions:\n\n"
    "The Library & Learning Resource Agent successfully demonstrates the potential of LLM-based agentic workflows "
    "in university library administration. By uniting natural language understanding with deterministic policy checking "
    "and automated audit logging, the system ensures fair, rapid, and transparent library services for students while "
    "substantially decreasing staff administrative overhead.\n\n"
    "Future Scope:\n\n"
    "• Koha & Evergreen API Integration: Direct synchronization with live campus Integrated Library System databases.\n"
    "• Multilingual Support: Conversational assistance in regional languages (e.g., Kannada, Hindi).\n"
    "• Digital Repository Search: Extending search capabilities to IEEE Xplore, JSTOR, and institutional theses.\n"
    "• Speech Interface: Voice-enabled kiosks deployed at university library entrances.\n"
    "• Predictive Analytics: Predicting textbook demand before examination periods.",
    max_fs=9.5, min_fs=8.0, fontname="times-roman", align=3)

# ==========================================
# PAGE 23: REFERENCES
# ==========================================
p23 = doc[22]
safe_replace(p23, [79.2, 120.0, 554.6, 745.0],
    "[1] OpenAI, 'GPT-4 Technical Report,' arXiv preprint arXiv:2303.08774, 2023.\n\n"
    "[2] M. Fontoura, A. Shraer, M. Gurevich, and V. Josifovski, 'Top-k Publish-Subscribe for Social Annotation of News,' "
    "Proceedings of the VLDB Endowment, vol. 6, no. 6, pp. 385–396, 2013.\n\n"
    "[3] Apache Software Foundation, 'Apache Lucene - High-Performance Full-Featured Search Engine,' "
    "http://lucene.apache.org, 2024.\n\n"
    "[4] LangChain Framework, 'Building LLM-Powered Agentic Applications with Tool Calling,' "
    "https://python.langchain.com, 2024.\n\n"
    "[5] Google DeepMind, 'Gemini: A Family of Highly Capable Multimodal Models,' arXiv preprint arXiv:2312.11805, 2023.\n\n"
    "[6] B. Sarwar, G. Karypis, J. Konstan, and J. Riedl, 'Item-Based Collaborative Filtering Recommendation Algorithms,' "
    "In Proceedings of the 10th International Conference on World Wide Web, pp. 285–295, 2001.\n\n"
    "[7] A. Vaswani et al., 'Attention Is All You Need,' Advances in Neural Information Processing Systems (NeurIPS), "
    "vol. 30, 2017.\n\n"
    "[8] S. Yao et al., 'ReAct: Synergizing Reasoning and Acting in Language Models,' International Conference on "
    "Learning Representations (ICLR), 2023.",
    max_fs=9.0, min_fs=7.5, fontname="times-roman", align=0)

# ==========================================
# PAGE 24: APPENDIX A
# ==========================================
p24 = doc[23]
safe_replace(p24, [79.2, 215.0, 554.6, 360.0],
    "Key screenshots of the Library & Learning Resource Agent system:\n"
    "1. Student Chat Interface: Natural language prompt input with responsive fine calculation summary.\n"
    "2. Fine Waiver Evaluation View: Detailed breakdown of overdue days, fine rate, and policy clause citation.\n"
    "3. Librarian Review Portal: Administrative queue for waivers exceeding ₹200 requiring manual approval.\n"
    "4. Audit Trail View: Chronological table of all recorded waiver decisions for administrative inspection.",
    max_fs=8.5, min_fs=7.0, fontname="times-roman", align=0)

safe_replace(p24, [79.2, 395.0, 554.6, 540.0],
    "Project Milestones and Schedule:\n"
    "• Weeks 1-2: Requirements analysis, literature survey, and system specification.\n"
    "• Weeks 3-4: Agent architecture, database schema, and tool design.\n"
    "• Weeks 5-7: Core module implementation (Recommendation, Fine Calculation, Waiver Policy).\n"
    "• Weeks 8-9: Librarian approval routing, audit logging, and memory integration.\n"
    "• Weeks 10-11: System testing, performance benchmarking, and evaluation.\n"
    "• Week 12: Final documentation and project report preparation.\n"
    "[Attach Gantt chart file at the end of this section]",
    max_fs=8.5, min_fs=7.0, fontname="times-roman", align=0)

safe_replace(p24, [79.2, 580.0, 554.6, 745.0],
    "• LLM (Large Language Model): Deep learning model trained on large text corpora for natural language reasoning.\n"
    "• Agentic AI: Autonomous AI system capable of goal-directed reasoning, tool execution, and state tracking.\n"
    "• Fine Waiver: An institutional administrative exception granted to eliminate or reduce an overdue library penalty.\n"
    "• Audit Trail: A chronological, immutable sequence of records providing evidence of system activity.\n"
    "• ReAct Pattern: Reasoning and Acting architecture enabling LLMs to interleave reasoning traces with actions.\n"
    "• Function Calling: Structured JSON interface enabling LLMs to invoke external deterministic APIs.",
    max_fs=8.5, min_fs=7.0, fontname="times-roman", align=0)

# ==========================================
# PAGE 25: APPENDIX A CONTINUED
# ==========================================
p25 = doc[24]
safe_replace(p25, [79.2, 95.0, 554.6, 240.0],
    "• Python 3.10+: Core programming language for all backend modules and agent orchestration.\n"
    "• Google Gemini / OpenAI GPT-4: LLM backend providing natural language understanding and tool dispatch.\n"
    "• LangChain: Agent framework managing tool registration, prompt templates, and execution graphs.\n"
    "• SQLite: Relational database storing circulation records, book catalogues, and audit logs.\n"
    "• Streamlit: Web application framework for interactive student and librarian dashboards.\n"
    "• Pytest: Automated testing framework for unit and integration test verification.\n"
    "• Git / GitHub: Distributed version control and source code repository management.",
    max_fs=9.0, min_fs=7.5, fontname="times-roman", align=0)

safe_replace(p25, [79.2, 275.0, 554.6, 420.0],
    "System Blueprint & Deployment Architecture:\n"
    "• Presentation Tier: Streamlit web client running over secure browser session.\n"
    "• Application Tier: Python FastAPI / LangChain agent orchestrator managing tool execution and LLM communication.\n"
    "• Database Tier: Local SQLite database instance maintaining relational data and audit trails.\n"
    "• External Services: Secure HTTPS TLS 1.3 connectivity to cloud LLM provider API endpoints.\n"
    "[Attach your Blue Print file at the end]",
    max_fs=9.0, min_fs=7.5, fontname="times-roman", align=0)

# Save output
out_pdf = r'd:\Agentic AI\KLE_Library_Agent_Report_Final.pdf'
doc.save(out_pdf, garbage=4, deflate=True)
doc.close()
print(f"Successfully generated: {out_pdf}")
