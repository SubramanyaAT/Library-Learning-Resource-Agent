"""Remove USN format section + add medical_receipt session key + add receipt upload in chat tab."""
import pathlib, re

app = pathlib.Path("app.py")
content = app.read_text(encoding="utf-8")

# ── 1. Remove USN hint block from left panel HTML ──────────────────────────
# Find the block from blank line before <!-- USN hint --> to </div>\n    """
usn_start = content.find("\n\n      <!-- USN hint -->")
usn_end   = content.find("    </div>\n    \"\"\"\n    return html")
if usn_start > 0 and usn_end > 0:
    # Replace: from usn_start to usn_end, keep the closing div + return
    content = content[:usn_start] + "\n    </div>\n    \"\"\"\n    return html" + content[usn_end + len("    </div>\n    \"\"\"\n    return html"):]
    print("✅ USN hint block removed")
else:
    print(f"⚠ USN block: start={usn_start}, end={usn_end} — skipping")

# ── 2. Add medical receipt upload widget after chat-box render ─────────────
# Insert before the "quick = ..." line in the chat tab
old_quick = "                quick = st.session_state.pop(\"quick_prompt\", None) if \"quick_prompt\" in st.session_state else None"

receipt_block = """                # ── Medical receipt uploader ──────────────────────────────
                with st.expander("📎 Attach Medical Receipt (for W2 Medical Waiver)", expanded=False):
                    st.markdown(
                        '<div style="font-size:.78rem;color:#64748b;margin-bottom:8px;">'
                        'Upload a scanned copy / photo of your medical certificate or hospital receipt. '
                        'It will be visible to the librarian when reviewing your W2 waiver request.</div>',
                        unsafe_allow_html=True
                    )
                    uploaded = st.file_uploader(
                        "Choose file (PDF, JPG, PNG)",
                        type=["pdf","jpg","jpeg","png"],
                        key="receipt_upload",
                        label_visibility="collapsed",
                    )
                    if uploaded:
                        import base64, io
                        file_bytes = uploaded.read()
                        b64 = base64.b64encode(file_bytes).decode()
                        st.session_state.medical_receipt = {
                            "filename": uploaded.name,
                            "type": uploaded.type,
                            "size_kb": round(len(file_bytes)/1024, 1),
                            "b64": b64,
                            "uploaded_at": tnow(),
                        }
                        st.success(f"✅ Receipt uploaded: **{uploaded.name}** ({st.session_state.medical_receipt['size_kb']} KB)")
                    elif st.session_state.get("medical_receipt"):
                        r = st.session_state.medical_receipt
                        st.info(f"📎 Current receipt: **{r['filename']}** ({r['size_kb']} KB) — uploaded at {r['uploaded_at']}")
                        if st.button("🗑 Remove receipt", key="rm_receipt"):
                            st.session_state.medical_receipt = None; st.rerun()

                quick = st.session_state.pop("quick_prompt", None) if "quick_prompt" in st.session_state else None"""

if old_quick in content:
    content = content.replace(old_quick, receipt_block, 1)
    print("✅ Medical receipt uploader added in chat tab")
else:
    print("⚠ Could not find quick_prompt line for receipt injection")

# ── 3. Attach receipt info to audit log when waiver message is sent ────────
# After agent response is appended, check if we should persist receipt to log
old_send = "                    st.session_state.messages.append({\"role\":\"agent\",\"content\":resp,\"time\":tnow()})\n                    st.rerun()"
new_send = """                    # If a medical receipt was uploaded, attach it to the latest pending waiver log
                    if st.session_state.get("medical_receipt") and (
                        "waiver" in msg_to_send.lower() or "medical" in msg_to_send.lower()
                    ):
                        receipt = st.session_state.medical_receipt
                        logs = load_json_file(AUDIT_LOG_FILE)
                        for lg in reversed(logs):
                            if lg.get("usn") == usn and lg.get("policy_clause") == "W2":
                                if not lg.get("medical_receipt"):
                                    lg["medical_receipt"] = {
                                        "filename": receipt["filename"],
                                        "size_kb": receipt["size_kb"],
                                        "uploaded_at": receipt["uploaded_at"],
                                        "type": receipt["type"],
                                        "b64": receipt["b64"],
                                    }
                                    save_json_file(AUDIT_LOG_FILE, logs)
                                    break
                    st.session_state.messages.append({"role":"agent","content":resp,"time":tnow()})
                    st.rerun()"""

if old_send in content:
    content = content.replace(old_send, new_send, 1)
    print("✅ Receipt-to-audit-log logic added")
else:
    print("⚠ Could not find agent-response append line for receipt attachment")

app.write_text(content, encoding="utf-8")

# ── 4. Verify syntax ───────────────────────────────────────────────────────
import ast
ast.parse(content)
print("✅ Syntax OK")
print(f"Total lines: {content.count(chr(10))}")
