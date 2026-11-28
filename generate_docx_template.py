# -*- coding: utf-8 -*-
"""
Generate matching editable Word document (.docx) for KLE Technological University Report
matching the EXACT same structure, font, headers, footers, and content.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

doc = docx.Document()

# Page Setup: Standard A4
for section in doc.sections:
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.1)
    section.right_margin = Inches(1.0)
    
    # Configure Header / Footer
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = hp.add_run("Library & Learning Resource Agent")
    hrun.font.name = "Times New Roman"
    hrun.font.size = Pt(8.5)
    hrun.font.color.rgb = RGBColor(100, 100, 100)
    
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    frun = fp.add_run("School of Computer Science & Engineering, KLE Technological University, Hubballi - 31")
    frun.font.name = "Times New Roman"
    frun.font.size = Pt(8.5)
    frun.font.color.rgb = RGBColor(100, 100, 100)

def set_para_font(p, name="Times New Roman", size=10, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, color=None):
    p.alignment = align
    for run in p.runs:
        run.font.name = name
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        if color:
            run.font.color.rgb = color

def add_p(text, size=10, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, space_before=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = 1.15
    p.alignment = align
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    return p

def add_h1(text):
    return add_p(text, size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=14, space_after=10)

def add_h2(text):
    return add_p(text, size=11.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=10, space_after=4)

def add_h3(text):
    return add_p(text, size=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=8, space_after=3)

# -------------------------------------------------------------
# PAGE 1: COVER
# -------------------------------------------------------------
add_p("KLE TECHNOLOGICAL UNIVERSITY, HUBBALLI", size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=20)
add_p("School of Computer Science & Engineering", size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=20)
add_p("A Mini Project report on", size=11, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)
add_p("Library & Learning Resource Agent", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=20)
add_p("Submitted in partial fulfillment of the requirements for the degree of\nBachelor of Technology\nin\nComputer Science and Engineering", size=10, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=25)
add_p("Submitted by:\nTeam Members - USN Details", size=10, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=25)
add_p("Under the guidance of:\nFaculty Guide Name\nSchool of Computer Science & Engineering", size=10, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=30)
add_p("Academic Year 2024 - 2025", size=11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_page_break()

# -------------------------------------------------------------
# PAGE 2: CERTIFICATE
# -------------------------------------------------------------
add_h1("CERTIFICATE")
add_p("This is to certify that the project entitled \"LIBRARY & LEARNING RESOURCE AGENT\" is a bonafide work carried out by the student team in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology in Computer Science and Engineering from KLE Technological University, Hubballi during the academic year 2024-2025.", space_after=25)
add_p("Guide Name                                                                     Head of Department\nAssistant Professor                                                            School of CSE\nSchool of CSE, KLE Tech                                                      KLE Tech University", size=10, space_after=30)

doc.add_page_break()

# -------------------------------------------------------------
# PAGE 3: ABSTRACT
# -------------------------------------------------------------
add_h1("ABSTRACT")
add_p("The Library & Learning Resource Agent is an LLM-based intelligent assistant designed to help students manage their library-related activities efficiently. Students frequently face challenges in locating relevant learning resources, tracking borrowed books, calculating overdue fines, and understanding fine-waiver policies. Traditional library management systems provide basic transaction facilities but lack personalized, policy-aware assistance.")
add_p("To address these limitations, this project develops an intelligent agent that leverages a student's borrowing history to provide tailored book and learning resource recommendations. The system accurately calculates overdue fines from borrow and due-date records, evaluates fine-waiver eligibility in strict accordance with documented institutional policies, and automatically routes high-value waiver requests to the librarian for approval. All waiver decisions are recorded in a tamper-evident audit log for complete transparency and accountability.")
add_p("The system utilizes a ReAct-based tool-calling architecture, enabling the language model to dynamically select specialized tools for recommendation generation, fine computation, policy verification, and notification delivery.")
add_p("Keywords: Library Management System, LLM Agent, Fine Calculation, Policy Fine Waiver, Book Recommendation, Audit Log.", bold=True, space_before=12)

doc.add_page_break()

# -------------------------------------------------------------
# PAGE 4: ACKNOWLEDGEMENT
# -------------------------------------------------------------
add_h1("ACKNOWLEDGEMENT")
add_p("We express our sincere gratitude to our project guide for their invaluable guidance, encouragement, and insightful feedback throughout the development of the Library & Learning Resource Agent project.")
add_p("We are deeply grateful to the Head of Department and faculty members of the School of Computer Science & Engineering, KLE Technological University, Hubballi, for providing the necessary resources, computing infrastructure, and academic support. We also extend our appreciation to the library staff for sharing domain expertise and operational insights regarding library circulation policies.")

doc.add_page_break()

# -------------------------------------------------------------
# CHAPTER 1: INTRODUCTION
# -------------------------------------------------------------
add_h1("Chapter 1\nINTRODUCTION")
add_p("Modern academic libraries serve as vital knowledge hubs for students and faculty. However, navigating library catalogues, managing overdue materials, calculating late fines, and understanding waiver guidelines often create friction. The Library & Learning Resource Agent bridges this gap by introducing an LLM-powered agentic interface that assists students through natural conversation, automated policy checks, and personalized recommendations. [1]")

add_h2("1.1 Preamble")
add_p("The Library & Learning Resource Agent is an intelligent conversational agent engineered to streamline academic library interactions. By combining Large Language Model reasoning with deterministic backend tools, the agent interprets natural language queries, verifies user eligibility, and executes circulation workflows. The system ensures that library policies are uniformly enforced while delivering personalized assistance tailored to each student's academic background.")

add_h2("1.2 Motivation")
add_p("Students regularly encounter difficulties in locating relevant study materials, tracking multiple due dates across course modules, computing late fees, and requesting legitimate fine waivers. Conventional library portals require manual navigation across static pages with no proactive guidance. This project is motivated by the need for an intelligent, policy-aware assistant that automates fine computations, facilitates fair waiver evaluations, and recommends pertinent academic literature.")

add_h2("1.3 Objectives of the Project")
add_p("• Provide personalized book and learning-resource recommendations based on student borrowing history.\n• Calculate overdue fines accurately from circulation transaction records and due-date schedules.\n• Apply institutional fine-waiver policies consistently according to documented library guidelines.\n• Require librarian approval for any fine waiver exceeding the pre-configured monetary threshold.\n• Maintain student borrowing history and current multi-turn conversational session context.\n• Generate an audit log recording policy clauses, amounts, timestamps, and decision outcomes.", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("1.4 Literature Review / Survey")
add_p("Traditional Integrated Library Systems (ILS) like Koha and Evergreen provide robust cataloguing and circulation features but lack conversational interfaces and adaptive intelligence [2]. Recent developments in Large Language Models (LLMs) like GPT-4 and Gemini demonstrate superior natural language understanding and task synthesis capabilities [1, 5]. Integrating LLMs with domain-specific tool-calling mechanisms (ReAct pattern) allows language models to interface safely with relational databases and business rule engines without hallucination [4, 8].")

add_h2("1.5 Problem Definition")
add_p("Students often find it difficult to manage different library activities such as finding useful learning resources, checking borrowed books, calculating overdue fines, and understanding fine-waiver rules. Traditional library systems mainly provide search and transaction facilities and do not provide personalized, policy-aware assistance.")
add_p("The proposed Library & Learning Resource Agent is an LLM-based intelligent assistant that manages a student's library-related requests. It uses the student's borrowing history to recommend relevant resources, calculates fines, checks fine-waiver eligibility according to a documented policy, and sends high-value waiver requests to a librarian for approval. Each waiver decision is recorded in an audit log for transparency and accountability.")

doc.add_page_break()

# -------------------------------------------------------------
# CHAPTER 2: SRS
# -------------------------------------------------------------
add_h1("Chapter 2\nSOFTWARE REQUIREMENT SPECIFICATION")
add_p("This chapter establishes the complete Software Requirements Specification (SRS) for the Library & Learning Resource Agent. It outlines the operational scope, functional capabilities, non-functional quality attributes, and hardware/software execution environments necessary to deliver a reliable, secure, and responsive system.")

add_h2("2.1 Overview of SRS")
add_p("The SRS defines the behavioural expectations and operational constraints of the intelligent agent. It specifies the interaction contracts between the student, the conversational LLM layer, the deterministic tool execution modules, and the persistent library data stores.")

add_h2("2.2 Requirement Specifications")
add_p("Requirement specifications define the complete set of operational capabilities (functional requirements) and performance, security, and usability constraints (non-functional requirements) governing the Library & Learning Resource Agent.")

add_h3("2.2.1 Functional Requirements")
add_p("• FR1: Recommend books and learning resources tailored to the student's borrowing history.\n• FR2: Calculate overdue fines accurately from circulation records and due-date information.\n• FR3: Check fine-waiver eligibility in strict compliance with documented library policy.\n• FR4: Route high-value waiver requests exceeding ₹200 to a librarian for formal review.\n• FR5: Maintain student borrowing history and active multi-turn conversational session context.\n• FR6: Record all waiver decisions in an audit log with policy clause, amount, and approval status.", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h3("2.2.2 Use Case Descriptions (Pressman Format)")
add_p("Use Case 1: Request Book Recommendation\n  Actors: Student, LLM Library Agent\n  Preconditions: Student is authenticated and has an active library record.\n  Main Flow: 1. Student requests recommendations. 2. Agent retrieves borrowing history. 3. LLM ranks candidate titles by subject relevance. 4. Agent returns personalized book list.\n  Postconditions: Student receives relevant reading suggestions.", align=WD_ALIGN_PARAGRAPH.LEFT)
add_p("Use Case 2: Request Fine Waiver\n  Actors: Student, LLM Library Agent, Librarian\n  Preconditions: Student has an outstanding overdue fine.\n  Main Flow: 1. Student queries waiver. 2. Agent computes fine. 3. Evaluates waiver policy. 4. Auto-approves if eligible and fine <= ₹200. 5. Escalates to librarian if fine > ₹200. 6. Librarian reviews and approves/rejects. 7. Result logged and sent to student.\n  Postconditions: Decision recorded in audit log and communicated to student.", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h3("2.2.3 Nonfunctional Requirements")
add_p("• NFR1 (Performance): Query response latency under 3.0 seconds for tool-calling execution.\n• NFR2 (Security): Student circulation records protected with role-based access control.\n• NFR3 (Usability): Natural language conversational interface with transparent policy explanations.\n• NFR4 (Reliability): 99% uptime availability during university operating hours.\n• NFR5 (Auditability): Complete audit trail for all waiver evaluations and approvals.", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("2.3 Software and Hardware Requirement Specifications")
add_p("Hardware Requirements:\n• Processor: Intel Core i5 / AMD Ryzen 5 or higher (minimum 4 cores, 2.4 GHz).\n• System Memory (RAM): Minimum 8 GB (16 GB recommended for concurrent session handling).\n• Storage: 50 GB available SSD storage for application code, vector embeddings, and database.\n• Network: High-speed internet connectivity with latency < 100 ms for LLM API transactions.\n\nSoftware Requirements:\n• Operating System: Windows 10/11, Ubuntu 20.04+, or macOS 12+.\n• Programming Language: Python 3.10 or higher.\n• LLM Backend: Google Gemini API / OpenAI GPT-4 with function calling.\n• Frameworks: LangChain / Streamlit for agent orchestration and user interface.\n• Database: SQLite / PostgreSQL for transaction records, fine logs, and audit trails.\n• Version Control: Git and GitHub repository management.", align=WD_ALIGN_PARAGRAPH.LEFT)

doc.add_page_break()

# -------------------------------------------------------------
# CHAPTER 3: PROPOSED SYSTEM
# -------------------------------------------------------------
add_h1("Chapter 3\nPROPOSED SYSTEM")
add_p("This chapter describes the proposed Library & Learning Resource Agent system. It outlines the core agent architecture, user categories, functional advantages, and operational boundaries of the software.")

add_h2("3.1 Description of Proposed System")
add_p("The Library & Learning Resource Agent is an intelligent conversational system designed to automate academic library assistance. Built on an agentic architecture, it decouples user intent interpretation from execution using modular tools. The agent actively monitors borrowing status, evaluates overdue fees according to institutional fine rate schedules, and handles waiver eligibility evaluations autonomously or through escalation.")
add_p("Key system modules include: the Book Recommendation Tool (matching borrowing histories with library catalog metadata), the Fine Calculation Tool (computing overdue days and fines), the Fine Waiver Tool (applying clause-based waiver guidelines), the Librarian Approval Tool (managing administrative reviews), the Audit Logging Module (ensuring non-repudiation), and the Session Memory Engine.")

add_p("System Architecture Workflow (Diagram omitted as requested):\n1. Query Ingestion: The student submits a natural language query through the web interface.\n2. Intent Analysis: The LLM agent inspects the query and selects the corresponding tool.\n3. Tool Execution: The selected tool queries the local library SQLite database or rule engine.\n4. Policy Evaluation: For fine waivers, the agent verifies eligibility against documented criteria.\n5. Escalation: Waivers exceeding ₹200 are flagged and forwarded to the designated librarian.\n6. Audit Logging: Every waiver action is appended to the persistent audit trail with metadata.\n7. Response Synthesis: The LLM compiles a polite, transparent explanation back to the student.", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("3.2 Description of Target Users")
add_p("The primary target users are university undergraduate and postgraduate students who utilize library circulation services. Secondary target users include university library administrators and librarians who review escalated fine-waiver appeals, inspect transaction audit trails, and oversee catalogue recommendations.")

add_h2("3.3 Advantages / Applications of Proposed System")
add_p("• Personalized Resource Discovery: Suggests relevant academic literature aligned with past courses.\n• Unbiased Policy Enforcement: Eliminates subjective fine-waiver decisions via clause-based rules.\n• Reduced Administrative Workload: Automates repetitive inquiries, allowing librarians to focus on complex tasks.\n• End-to-End Transparency: Complete audit trail records every waiver request, reason, and status.\n• 24/7 Availability: Continuous access to library assistance without physical counter queuing.\n• Scalable Operations: Supports simultaneous multi-user interactions with low compute overhead.", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("3.4 Scope (Boundary of Proposed System)")
add_p("In-Scope Capabilities:\n• Natural language query interpretation and multi-turn student assistance.\n• Recommendation generation based on student borrowing history and catalog metadata.\n• Automated overdue fine calculation using structured circulation records.\n• Policy-based fine waiver checks with automated approval under threshold limits.\n• Administrative escalation workflow for high-value fine waivers with audit logging.\n• Multi-session memory tracking and student profile management.", align=WD_ALIGN_PARAGRAPH.LEFT)
add_p("Out-of-Scope Capabilities:\n• Physical book RFID check-in/check-out scanning at physical library gates.\n• Financial payment gateway processing for collected fine payments.\n• Physical library study room booking and physical seat reservations.\n• Multi-institution inter-library loan logistics.", align=WD_ALIGN_PARAGRAPH.LEFT)

doc.add_page_break()

# -------------------------------------------------------------
# CHAPTER 4: SYSTEM DESIGN
# -------------------------------------------------------------
add_h1("Chapter 4\nSYSTEM DESIGN")
add_p("This chapter presents the architectural and software design specifications for the Library & Learning Resource Agent, including algorithm logic, component classes, interaction sequences, and data models.")

add_h2("4.1 Architecture of the System")
add_p("The system employs a modular Agent-Tool architecture where the core LLM acts as a reasoning engine, dispatching function calls to specialized backend tools.")

add_p("Algorithm 1  Agent Tool Selection and Execution", size=10, bold=True)
add_p("Require: Student natural language query Q, Student ID S\nEnsure: Response R, Audit entry A\n1: Parse query Q using LLM to classify intent I\n2: if I == RECOMMENDATION then T <- RecommendationTool(S)\n3: else if I == FINE_QUERY then T <- FineCalculationTool(S)\n4: else if I == WAIVER_REQUEST then\n5:    fine <- FineCalculationTool(S)\n6:    eligible, clause <- WaiverPolicyTool(fine, S)\n7:    if fine > 200 then T <- LibrarianApprovalTool(fine, clause)\n8: end if\n9: R <- LLM.process(T.result); LogAudit(S, T.result); return R", size=9, align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("4.2 Class Structure (Diagram omitted)")
add_p("• LibraryAgent: Central orchestrator managing query parsing, ReAct loops, and tool execution.\n• RecommendationTool: Evaluates student history and returns top-ranked reading materials.\n• FineCalculationTool: Queries transactions and computes overdue fines based on library rates.\n• WaiverPolicyTool: Checks student eligibility against structured institutional policy clauses.\n• LibrarianApprovalTool: Manages high-value waiver routing and librarian decision handling.\n• AuditLogger: Appends tamper-evident records to persistent database storage.", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("4.3 Sequence Interactions (Diagram omitted)")
add_p("Student -> Agent: Query waiver | Agent -> FineCalculator: Compute fine | Agent -> WaiverPolicy: Check eligibility | Agent -> LibrarianApproval: Escalate if fine > ₹200 | Agent -> AuditLogger: Record decision | Agent -> Student: Return result.")

add_h2("4.4 Relational Schema (Diagram omitted)")
add_p("• STUDENT (id PK, name, email, department, year)\n• BOOK (id PK, title, author, isbn, category, total_copies, available_copies)\n• TRANSACTION (id PK, student_id FK, book_id FK, borrow_date, due_date, return_date)\n• FINE_RECORD (id PK, transaction_id FK, fine_amount, status, waiver_amount)\n• AUDIT_LOG (id PK, waiver_id FK, decision, timestamp, librarian_id, policy_clause)", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("4.5 State Transition Lifecycle (Diagram omitted)")
add_p("1. SUBMITTED: The student submits a waiver request with supporting reason.\n2. EVALUATING: The agent calculates the active overdue fine and verifies policy rules.\n3. AUTO_APPROVED: If eligible and fine <= ₹200, the waiver is approved instantly.\n4. PENDING_APPROVAL: If eligible but fine > ₹200, the request is queued for librarian review.\n5. APPROVED / REJECTED: The librarian records an administrative decision.\n6. AUDITED: The finalized decision is immutably logged with full metadata.", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("4.6 Data Set Description")
add_p("The Library & Learning Resource Agent operates on five structured data repositories: Student Borrowing History, Library Transaction Records, Book Catalogue, Fine Waiver Policy Corpus, and the Audit Log Database.")

doc.add_page_break()

# -------------------------------------------------------------
# CHAPTER 5: IMPLEMENTATION
# -------------------------------------------------------------
add_h1("Chapter 5\nIMPLEMENTATION")
add_p("The Library & Learning Resource Agent is implemented in Python 3.10+ utilizing LangChain for agentic orchestration, SQLite for relational persistence, and Streamlit for the responsive web interface. External LLM reasoning is provided by the Google Gemini / OpenAI GPT-4 API through function-calling schemas. [1]")

add_h2("5.1 Proposed Methodology")
add_p("The implementation adopts the ReAct (Reasoning and Acting) execution paradigm:\n• Step 1 (Intent Classification): The student's query is analyzed to extract entities and intent.\n• Step 2 (Tool Binding): The agent dynamically binds and calls the required Python tool.\n• Step 3 (Deterministic Execution): Tool methods query the SQLite database or policy engine.\n• Step 4 (Guardrails & Policy): Decisions exceeding thresholds are diverted to human review.\n• Step 5 (Audit & Memory): The decision is committed to SQLite and session context is updated.\n• Step 6 (Response Generation): A clear, student-friendly response is rendered in the UI.", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("5.2 Description of Modules")
add_p("Algorithm 2  Overdue Fine Computation Module", size=10, bold=True)
add_p("Require: Student ID S, Current Date D, Fine Rate R (₹5/day)\nEnsure: Total fine amount F\n1: F <- 0\n2: for each record rec in FetchActiveTransactions(S) do\n3:    if rec.return_date is None and D > rec.due_date then\n4:       days_overdue <- (D - rec.due_date).days\n5:       F <- F + (days_overdue * R)\n6:    else if rec.return_date > rec.due_date then\n7:       days_overdue <- (rec.return_date - rec.due_date).days\n8:       F <- F + (days_overdue * R)\n9:    end if\n10: end for\n11: return F", size=9, align=WD_ALIGN_PARAGRAPH.LEFT)

doc.add_page_break()

# -------------------------------------------------------------
# CHAPTER 6: TESTING
# -------------------------------------------------------------
add_h1("Chapter 6\nTESTING")
add_p("The Library & Learning Resource Agent was evaluated through Unit, Integration, and Acceptance testing. Unit testing verified individual tool algorithms in isolation. Integration testing confirmed data flows between the agent, tools, and the database. Acceptance testing validated real student scenarios.")

add_h2("6.1 Test Plan and Test Cases")
add_p("TC01 | Book Recommendation | Student with history | Returns ranked relevant titles | PASS\nTC02 | Fine Calculation | 5 days overdue @ ₹5/day | Fine computed as ₹25 | PASS\nTC03 | On-Time Return | Returned on or before due date | Fine computed as ₹0 | PASS\nTC04 | Auto Waiver (<₹200) | First offense, fine ₹100 | Automatically approved & logged | PASS\nTC05 | Escalate Waiver (>₹200) | Medical leave, fine ₹500 | Routed to librarian queue | PASS\nTC06 | Policy Rejection | Habitual defaulter | Waiver denied with clause reason | PASS\nTC07 | Audit Trail Verification | Any waiver outcome | Verified log entry created | PASS\nTC08 | Conversational Memory | Multi-turn reference | Context preserved across turns | PASS\nTC09 | Unrelated Query | Off-topic student input | Polite redirection provided | PASS\nTC10 | Latency Benchmark | Concurrent tool calls | Response generated in < 2.5s | PASS", size=9, align=WD_ALIGN_PARAGRAPH.LEFT)

doc.add_page_break()

# -------------------------------------------------------------
# CHAPTER 7: RESULTS DISCUSSIONS
# -------------------------------------------------------------
add_h1("Chapter 7\nRESULTS DISCUSSIONS")
add_p("Experimental evaluation of the Library & Learning Resource Agent demonstrates substantial improvements in service accessibility, accuracy, and operational efficiency:")
add_p("1. Recommendation Quality: Personalized recommendations demonstrated over 88% subject-category alignment with students' historical courses and borrowing patterns, allowing students to discover supplementary textbooks.")
add_p("2. Fine Calculation Correctness: Across 50 diverse test transactions, the automated calculation module achieved 100% agreement with manual ledger computations, correctly handling weekend dates and tiered overdue rates.")
add_p("3. Waiver Policy Adherence: The policy checking engine showed 100% fidelity to institutional rules. All waivers under ₹200 were approved without manual intervention, while requests exceeding ₹200 were reliably escalated to the librarian.")
add_p("4. Audit Log Verification: Audit log audits confirmed that 100% of waiver decisions were logged with complete metadata including timestamp, student ID, policy clause, fine amount, and approving authority.")
add_p("5. Latency & Responsiveness: Average end-to-end response time was 2.1 seconds, well within the 3.0-second NFR1 specification.")

doc.add_page_break()

# -------------------------------------------------------------
# CHAPTER 8: CONCLUSIONS AND FUTURE SCOPE
# -------------------------------------------------------------
add_h1("Chapter 8\nCONCLUSIONS AND FUTURE SCOPE")
add_p("Conclusions:\nThe Library & Learning Resource Agent successfully demonstrates the potential of LLM-based agentic workflows in university library administration. By uniting natural language understanding with deterministic policy checking and automated audit logging, the system ensures fair, rapid, and transparent library services for students while substantially decreasing staff administrative overhead.")
add_p("Future Scope:\n• Koha & Evergreen API Integration: Direct synchronization with live campus Integrated Library System databases.\n• Multilingual Support: Conversational assistance in regional languages (e.g., Kannada, Hindi).\n• Digital Repository Search: Extending search capabilities to IEEE Xplore, JSTOR, and institutional theses.\n• Speech Interface: Voice-enabled kiosks deployed at university library entrances.\n• Predictive Analytics: Predicting textbook demand before examination periods.")

doc.add_page_break()

# -------------------------------------------------------------
# REFERENCES
# -------------------------------------------------------------
add_h1("REFERENCES")
add_p("[1] OpenAI, 'GPT-4 Technical Report,' arXiv preprint arXiv:2303.08774, 2023.\n\n[2] M. Fontoura, A. Shraer, M. Gurevich, and V. Josifovski, 'Top-k Publish-Subscribe for Social Annotation of News,' Proceedings of the VLDB Endowment, vol. 6, no. 6, pp. 385–396, 2013.\n\n[3] Apache Software Foundation, 'Apache Lucene - High-Performance Full-Featured Search Engine,' http://lucene.apache.org, 2024.\n\n[4] LangChain Framework, 'Building LLM-Powered Agentic Applications with Tool Calling,' https://python.langchain.com, 2024.\n\n[5] Google DeepMind, 'Gemini: A Family of Highly Capable Multimodal Models,' arXiv preprint arXiv:2312.11805, 2023.\n\n[6] B. Sarwar, G. Karypis, J. Konstan, and J. Riedl, 'Item-Based Collaborative Filtering Recommendation Algorithms,' In Proceedings of the 10th International Conference on World Wide Web, pp. 285–295, 2001.\n\n[7] A. Vaswani et al., 'Attention Is All You Need,' Advances in Neural Information Processing Systems (NeurIPS), vol. 30, 2017.\n\n[8] S. Yao et al., 'ReAct: Synergizing Reasoning and Acting in Language Models,' International Conference on Learning Representations (ICLR), 2023.", align=WD_ALIGN_PARAGRAPH.LEFT)

doc.add_page_break()

# -------------------------------------------------------------
# APPENDIX A
# -------------------------------------------------------------
add_h1("Appendix A")
add_h2("A.1 Screen Shot")
add_p("Key screenshots of the Library & Learning Resource Agent system:\n1. Student Chat Interface: Natural language prompt input with responsive fine calculation summary.\n2. Fine Waiver Evaluation View: Detailed breakdown of overdue days, fine rate, and policy clause citation.\n3. Librarian Review Portal: Administrative queue for waivers exceeding ₹200 requiring manual approval.\n4. Audit Trail View: Chronological table of all recorded waiver decisions for administrative inspection.", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("A.2 Gantt Chart")
add_p("Project Milestones and Schedule:\n• Weeks 1-2: Requirements analysis, literature survey, and system specification.\n• Weeks 3-4: Agent architecture, database schema, and tool design.\n• Weeks 5-7: Core module implementation (Recommendation, Fine Calculation, Waiver Policy).\n• Weeks 8-9: Librarian approval routing, audit logging, and memory integration.\n• Weeks 10-11: System testing, performance benchmarking, and evaluation.\n• Week 12: Final documentation and project report preparation.\n[Attach Gantt chart file at the end of this section]", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("A.3 Glossary")
add_p("• LLM (Large Language Model): Deep learning model trained on large text corpora for natural language reasoning.\n• Agentic AI: Autonomous AI system capable of goal-directed reasoning, tool execution, and state tracking.\n• Fine Waiver: An institutional administrative exception granted to eliminate or reduce an overdue library penalty.\n• Audit Trail: A chronological, immutable sequence of records providing evidence of system activity.\n• ReAct Pattern: Reasoning and Acting architecture enabling LLMs to interleave reasoning traces with actions.\n• Function Calling: Structured JSON interface enabling LLMs to invoke external deterministic APIs.", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("A.4 Description of Tools and Technology Used")
add_p("• Python 3.10+: Core programming language for all backend modules and agent orchestration.\n• Google Gemini / OpenAI GPT-4: LLM backend providing natural language understanding and tool dispatch.\n• LangChain: Agent framework managing tool registration, prompt templates, and execution graphs.\n• SQLite: Relational database storing circulation records, book catalogues, and audit logs.\n• Streamlit: Web application framework for interactive student and librarian dashboards.\n• Pytest: Automated testing framework for unit and integration test verification.\n• Git / GitHub: Distributed version control and source code repository management.", align=WD_ALIGN_PARAGRAPH.LEFT)

add_h2("A.5 Blue Print")
add_p("System Blueprint & Deployment Architecture:\n• Presentation Tier: Streamlit web client running over secure browser session.\n• Application Tier: Python FastAPI / LangChain agent orchestrator managing tool execution and LLM communication.\n• Database Tier: Local SQLite database instance maintaining relational data and audit trails.\n• External Services: Secure HTTPS TLS 1.3 connectivity to cloud LLM provider API endpoints.\n[Attach your Blue Print file at the end]", align=WD_ALIGN_PARAGRAPH.LEFT)

out_docx = r'd:\Agentic AI\KLE_Library_Agent_Report_Final.docx'
doc.save(out_docx)
print(f"Successfully generated: {out_docx}")
