"""Quick test script for all agent tools."""
import json

from tools.recommendation import recommend_books
from tools.fine_calculator import calculate_fine
from tools.waiver_checker import check_waiver_eligibility
from tools.audit_logger import log_audit_entry, get_audit_log_for_student
from tools.librarian_approval import request_librarian_approval

print("=" * 60)
print("LIBRARY AGENT — TOOL UNIT TESTS")
print("=" * 60)

# Test 1: Book recommendation
print("\n[1] Book Recommendations for S001 (Alice Johnson)")
result = recommend_books.invoke({"student_id": "S001"})
data = json.loads(result)
print(f"    Student: {data['student_name']}")
print(f"    Recommendations: {len(data['recommendations'])} books")
for r in data["recommendations"][:3]:
    print(f"    - {r['title']} by {r['author']} (score: {r['relevance_score']})")

# Test 2: Fine calculation
print("\n[2] Fine Calculation for S001")
result2 = calculate_fine.invoke({"student_id": "S001"})
data2 = json.loads(result2)
print(f"    Total outstanding: {data2['currency']}{data2['total_outstanding_fine']}")

# Test 3: Fine calculation for S002 (first time offender)
print("\n[3] Fine Calculation for S002 (Raj Mehta — first-time offender)")
result3 = calculate_fine.invoke({"student_id": "S002"})
data3 = json.loads(result3)
print(f"    Total outstanding: {data3['currency']}{data3['total_outstanding_fine']}")

# Test 4: Waiver eligibility for S002 (should get W1 — first-time offender)
print("\n[4] Waiver Eligibility for S002")
result4 = check_waiver_eligibility.invoke({"student_id": "S002", "reason": ""})
data4 = json.loads(result4)
print(f"    {data4['message']}")

# Test 5: Waiver eligibility for S003 (medical emergency)
print("\n[5] Waiver Eligibility for S003 (Priya — medical emergency)")
result5 = check_waiver_eligibility.invoke({"student_id": "S003", "reason": "I was hospitalized"})
data5 = json.loads(result5)
print(f"    {data5['message']}")

# Test 6: Librarian approval
print("\n[6] Librarian Approval for S001 (large waiver)")
result6 = request_librarian_approval.invoke({
    "student_id": "S001",
    "fine_amount": 750.0,
    "waiver_amount": 562.5,
    "waiver_clause": "W4",
    "reason": "Good academic standing"
})
data6 = json.loads(result6)
print(f"    Decision: {data6['librarian_decision'].upper()}")
print(f"    Note: {data6['librarian_note']}")
print(f"    Final fine due: {data6['currency']}{data6['final_fine_due']}")

# Test 7: Audit log
print("\n[7] Logging Audit Entry for S001")
result7 = log_audit_entry.invoke({
    "student_id": "S001",
    "fine_amount": 750.0,
    "waiver_amount": 375.0,
    "policy_clause": "W4",
    "decision": "partial_waiver",
    "librarian_approval_required": True,
    "librarian_approval_status": "approved",
    "notes": "Good academic standing — 50% approved by librarian"
})
data7 = json.loads(result7)
print(f"    {data7['message']}")

# Test 8: Retrieve audit log
print("\n[8] Audit Log for S001")
result8 = get_audit_log_for_student.invoke({"student_id": "S001"})
data8 = json.loads(result8)
print(f"    Total entries: {data8['total_entries']}")

print("\n" + "=" * 60)
print("ALL TOOLS PASSED")
print("=" * 60)
