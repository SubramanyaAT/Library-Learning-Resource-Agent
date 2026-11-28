"""
Library & Learning Resource Agent -- Streamlit Web App
KLE Technological University - Agentic AI Course Project v2

Features:
- KLE-style university portal UI (top navbar, profile hero)
- MongoDB integration: student logins saved to student_list, approvals to librarian
- Fine policy: First 10 days FREE after due date, then Rs2/day per book (cap Rs200/book)
- UPI QR code payment (9110607686@ibl)
- Medical waiver flow: upload receipt -> librarian approves -> fine zeroed
- Agent shown ONLY when robot button clicked (not on page load)
- Full transaction inquiry support in agent
"""
import json, os, re, hmac, io, base64
from datetime import datetime, date, timedelta
from html import escape
import streamlit as st
import pandas as pd
from dotenv import load_dotenv
load_dotenv()

st.set_page_config(
    page_title="KLE Library | Learning Resource Agent",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==============================================================================
# CSS - KLE Tech University Style
# ==============================================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
*,*::before,*::after{box-sizing:border-box;}
html,body,div{font-family:'Inter',sans-serif!important;}
#MainMenu,footer,header,[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarCollapsedControl"],
section[data-testid="stSidebar"],
[data-testid="stSidebar"]{display:none!important;visibility:hidden!important;width:0!important;}
.main .block-container{padding:0!important;max-width:100%!important;}
::-webkit-scrollbar{width:4px}
::-webkit-scrollbar-track{background:#0f172a}
::-webkit-scrollbar-thumb{background:#334155;border-radius:4px}
.kle-navbar{background:#25211f;border-bottom:3px solid #b5161d;padding:0 24px;
  display:flex;align-items:center;justify-content:space-between;height:60px;
  position:sticky;top:0;z-index:999;}
.kle-brand{display:flex;align-items:center;gap:12px;}
.kle-brand-text{font-size:.9rem;font-weight:700;color:#fff!important;line-height:1.3;}
.kle-nav-links{display:flex;align-items:center;gap:4px;}
.kle-nav-badge{background:#b5161d;color:#fff!important;font-size:.6rem;font-weight:700;
  padding:2px 6px;border-radius:10px;margin-left:4px;}
.kle-usn-tag{font-size:.72rem;color:#ccc!important;font-family:monospace;
  background:rgba(255,255,255,.07);padding:4px 10px;border-radius:4px;}
.kle-profile-hero{background:linear-gradient(135deg,#292422 0%,#1a1714 60%,#1f0709 100%);
  border-bottom:1px solid #3a3330;padding:24px 32px 16px;position:relative;overflow:hidden;}
.kle-profile-hero::before{content:'';position:absolute;top:-80px;right:-80px;
  width:280px;height:280px;background:radial-gradient(circle,rgba(181,22,29,.18) 0%,transparent 70%);
  border-radius:50%;pointer-events:none;}
.kle-hero-photo{width:74px;height:74px;border-radius:50%;
  display:flex;align-items:center;justify-content:center;
  font-size:1.7rem;font-weight:900;color:#fff!important;
  border:3px solid rgba(181,22,29,.4);flex-shrink:0;}
.kle-hero-name{font-size:1.3rem;font-weight:800;color:#fff!important;margin-bottom:2px;}
.kle-hero-sub{font-size:.8rem;color:#aaa!important;}
.kle-hero-usn{display:inline-block;font-family:monospace;font-size:.7rem;
  color:#ccc!important;background:rgba(255,255,255,.07);padding:3px 10px;border-radius:4px;margin-top:5px;}
.stat-card{background:#292422;border:1px solid #3a3330;border-radius:10px;padding:14px 16px;
  position:relative;overflow:hidden;transition:transform .2s,box-shadow .2s;}
.stat-card:hover{transform:translateY(-2px);box-shadow:0 8px 24px rgba(0,0,0,.4);}
.stat-card::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;border-radius:10px 10px 0 0;}
.stat-card.red::before{background:#b5161d;}
.stat-card.amber::before{background:#f59e0b;}
.stat-card.green::before{background:#10b981;}
.stat-card.blue::before{background:#6366f1;}
.stat-icon{font-size:1.2rem;margin-bottom:6px;}
.stat-val{font-size:1.7rem;font-weight:900;color:#f8fafc!important;line-height:1;}
.stat-label{font-size:.65rem;font-weight:700;color:#64748b!important;text-transform:uppercase;letter-spacing:.8px;margin-top:3px;}
.stat-sub{font-size:.65rem;color:#475569!important;margin-top:2px;}
.section-title{font-size:.68rem;font-weight:700;color:#64748b!important;text-transform:uppercase;
  letter-spacing:1px;margin-bottom:8px;padding-bottom:5px;border-bottom:1px solid #3a3330;}
.info-card{background:#292422;border:1px solid #3a3330;border-radius:10px;padding:14px;margin-bottom:8px;}
.info-card:hover{border-color:#4a3f3b;}
.card-row{display:flex;justify-content:space-between;align-items:center;
  padding:5px 0;border-bottom:1px solid #2e2826;font-size:.78rem;}
.card-row:last-child{border-bottom:none;}
.card-label{color:#64748b!important;font-weight:500;}
.card-value{color:#e2e8f0!important;font-weight:600;text-align:right;}
.book-card{background:#292422;border:1px solid #3a3330;border-left:3px solid #3a3330;
  border-radius:10px;padding:12px 14px;margin-bottom:8px;transition:all .2s;}
.book-card.overdue{border-left-color:#b5161d;background:rgba(181,22,29,.03);}
.book-card.active{border-left-color:#10b981;}
.book-card:hover{background:#2e2825;}
.book-title{font-weight:600;font-size:.86rem;color:#f1f5f9!important;margin-bottom:2px;}
.book-author{font-size:.73rem;color:#64748b!important;}
.book-meta{font-size:.7rem;color:#475569!important;margin-top:6px;}
.badge{display:inline-block;padding:2px 8px;border-radius:20px;font-size:.67rem;font-weight:600;}
.badge-green{background:rgba(16,185,129,.12);color:#10b981!important;border:1px solid rgba(16,185,129,.25);}
.badge-amber{background:rgba(245,158,11,.12);color:#f59e0b!important;border:1px solid rgba(245,158,11,.25);}
.badge-red{background:rgba(181,22,29,.12);color:#e85b63!important;border:1px solid rgba(181,22,29,.3);}
.badge-blue{background:rgba(99,102,241,.12);color:#818cf8!important;border:1px solid rgba(99,102,241,.25);}
.stTabs [data-baseweb="tab-list"]{background:#1e1a18!important;border:1px solid #3a3330!important;
  border-radius:8px!important;padding:3px!important;gap:2px!important;}
.stTabs [data-baseweb="tab"]{background:transparent!important;border-radius:6px!important;
  color:#64748b!important;font-weight:500!important;font-size:.8rem!important;padding:6px 12px!important;border:none!important;}
.stTabs [aria-selected="true"]{background:#b5161d!important;color:#fff!important;box-shadow:0 2px 8px rgba(181,22,29,.3)!important;}
.stTabs [data-baseweb="tab-panel"]{padding-top:14px!important;background:transparent!important;}
.stTextInput>div>div>input{background:#1e1a18!important;border:1.5px solid #3a3330!important;
  border-radius:6px!important;color:#f1f5f9!important;font-size:.86rem!important;padding:9px 13px!important;}
.stTextInput>div>div>input:focus{border-color:#b5161d!important;box-shadow:0 0 0 3px rgba(181,22,29,.12)!important;}
.stTextInput>label{color:#94a3b8!important;font-size:.76rem!important;}
.stTextInput>div{background:transparent!important;}
.stButton>button{background:linear-gradient(135deg,#b5161d,#8a1015)!important;
  color:#fff!important;border:none!important;border-radius:6px!important;
  font-weight:600!important;font-size:.82rem!important;padding:8px 18px!important;
  box-shadow:0 2px 10px rgba(181,22,29,.25)!important;transition:all .2s!important;}
.stButton>button:hover{transform:translateY(-1px)!important;box-shadow:0 5px 18px rgba(181,22,29,.4)!important;}
.stButton>button p,.stButton>button span{color:#fff!important;}
.btn-ghost .stButton>button{background:#1e1a18!important;color:#94a3b8!important;
  border:1px solid #3a3330!important;box-shadow:none!important;}
.btn-ghost .stButton>button:hover{background:rgba(181,22,29,.08)!important;color:#e85b63!important;
  border-color:#b5161d!important;transform:none!important;}
.btn-ghost .stButton>button p,.btn-ghost .stButton>button span{color:#94a3b8!important;}
.btn-success .stButton>button{background:linear-gradient(135deg,#10b981,#059669)!important;box-shadow:0 2px 10px rgba(16,185,129,.2)!important;}
.btn-success .stButton>button p,.btn-success .stButton>button span{color:#fff!important;}
.btn-warn .stButton>button{background:linear-gradient(135deg,#f59e0b,#d97706)!important;}
.btn-warn .stButton>button p,.btn-warn .stButton>button span{color:#fff!important;}
.btn-danger2 .stButton>button{background:linear-gradient(135deg,#ef4444,#dc2626)!important;}
.btn-danger2 .stButton>button p,.btn-danger2 .stButton>button span{color:#fff!important;}
.stSuccess{background:rgba(16,185,129,.07)!important;border:1px solid rgba(16,185,129,.2)!important;border-radius:8px!important;}
.stError{background:rgba(239,68,68,.07)!important;border:1px solid rgba(239,68,68,.2)!important;border-radius:8px!important;}
.stWarning{background:rgba(245,158,11,.07)!important;border:1px solid rgba(245,158,11,.2)!important;border-radius:8px!important;}
.stInfo{background:rgba(99,102,241,.07)!important;border:1px solid rgba(99,102,241,.2)!important;border-radius:8px!important;}
[data-testid="metric-container"]{background:#292422!important;border:1px solid #3a3330!important;border-radius:10px!important;padding:12px 16px!important;}
[data-testid="stMetricLabel"],[data-testid="stMetricLabel"] p{color:#64748b!important;}
[data-testid="stMetricValue"],[data-testid="stMetricValue"] div{color:#f8fafc!important;font-weight:800!important;}
[data-testid="stDataFrame"]{border:1px solid #3a3330!important;border-radius:10px!important;}
[data-testid="stExpander"]{background:#292422!important;border:1px solid #3a3330!important;border-radius:10px!important;margin-bottom:8px!important;}
[data-testid="stExpander"] summary{color:#cbd5e1!important;font-weight:600!important;}
p,span,label,li,h1,h2,h3,h4,div,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] span,
[data-testid="stMarkdownContainer"] div,
[data-testid="stText"]{color:#e2e8f0!important;}
.chat-box{background:#1a1714;border:1px solid #3a3330;border-radius:12px;
  padding:14px;min-height:360px;max-height:460px;overflow-y:auto;}
.chat-msg-user{display:flex;justify-content:flex-end;margin:7px 0;}
.chat-msg-agent{display:flex;justify-content:flex-start;align-items:flex-start;margin:7px 0;gap:8px;}
.bubble-user{background:linear-gradient(135deg,#b5161d,#8a1015);color:#fff!important;
  border-radius:14px 14px 3px 14px;padding:9px 13px;max-width:72%;font-size:.83rem;line-height:1.6;}
.bubble-agent{background:#292422;color:#e2e8f0!important;border:1px solid #3a3330;
  border-radius:3px 14px 14px 14px;padding:10px 13px;max-width:76%;font-size:.83rem;line-height:1.75;}
.bubble-agent b,.bubble-agent strong{color:#e85b63!important;}
.agent-av{width:28px;height:28px;border-radius:50%;background:linear-gradient(135deg,#b5161d,#8a1015);
  display:flex;align-items:center;justify-content:center;font-size:.8rem;flex-shrink:0;margin-top:2px;}
.chat-time{font-size:.6rem;color:#475569!important;margin-top:2px;}
.pay-panel{background:linear-gradient(135deg,#1e1a18,#2a1f1e);
  border:1px solid rgba(181,22,29,.3);border-radius:12px;padding:18px;text-align:center;}
.pay-amount{font-size:1.9rem;font-weight:900;color:#e85b63!important;margin:7px 0;}
.pay-upi{font-size:.78rem;color:#94a3b8!important;font-family:monospace;}
.upi-steps{background:#1d1a19;border:1px solid #3a3330;border-radius:10px;padding:10px 12px;margin-top:12px;
  display:block;overflow:visible;line-height:1.8;font-size:.76rem;color:#e2e8f0!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.02);}
.upi-steps b{color:#f8fafc!important;}
.upi-steps code{background:rgba(255,255,255,.04);color:#f8fafc!important;padding:2px 6px;border-radius:4px;
  border:1px solid rgba(148,163,184,.2);font-family:ui-monospace,SFMono-Regular,Consolas,monospace;}
.waiver-card{background:#1e1a18;border:1px solid #3a3330;border-left:4px solid #f59e0b;
  border-radius:10px;padding:14px 16px;margin-bottom:10px;}
.medical-panel{background:rgba(181,22,29,.05);border:1px solid rgba(181,22,29,.25);
  border-radius:10px;padding:14px;margin:10px 0;}
/* Floating agent button */
.st-key-agent_fab_toggle button{
  width:64px!important;height:64px!important;border-radius:50%!important;
  background:linear-gradient(135deg,#b5161d,#8a1015)!important;
  border:3px solid #e85b63!important;color:#fff!important;font-size:1.5rem!important;
  position:fixed!important;right:22px!important;bottom:22px!important;
  z-index:9999!important;box-shadow:0 6px 24px rgba(181,22,29,.55)!important;
  padding:0!important;min-width:64px!important;min-height:64px!important;
}
.st-key-agent_fab_toggle button p,.st-key-agent_fab_toggle button span{
  color:#fff!important;font-size:1.5rem!important;line-height:1!important;
}
.stApp{background:#1a1714!important;}
.main .block-container:has(.kle-login-title){padding:0!important;max-width:none!important;min-height:100vh;}
.stApp:has(.kle-login-title) .main{padding:0!important;}
.stApp [data-testid="stHorizontalBlock"]:has(.kle-login-title)>[data-testid="stColumn"]:first-child{
  background:#292422!important;padding:30px 2.35vw 24px!important;min-height:100vh;
}
.stApp [data-testid="stHorizontalBlock"]:has(.kle-login-title)>[data-testid="stColumn"]:last-child{
  background:#b5161d!important;padding:24px 3vw 50px!important;min-height:100vh;
  display:flex;flex-direction:column;justify-content:center;
}
.kle-login-brand{display:flex;align-items:center;gap:16px;margin:0 0 68px;}
.kle-login-brand img{width:90px;height:76px;object-fit:contain;}
.kle-login-welcome h2{font-size:1.5rem;margin:0 0 20px;color:#fff!important;}
.kle-login-welcome p{font-size:.88rem;line-height:1.62;color:#f1eeee!important;}
.kle-login-link{font-size:.85rem;font-weight:700;color:#42c0c7!important;margin:12px 0 36px;}
.kle-login-card{max-width:560px;margin:0 auto;width:100%;padding:22px 25px;
  background:rgba(153,10,17,.18);border:1px solid rgba(120,0,0,.16);
  box-shadow:0 4px 10px rgba(0,0,0,.16);}
.kle-login-card .kle-login-title{margin:14px 0 32px;max-width:390px;font-size:1.25rem;line-height:1.45;}
.stApp:has(.kle-login-title) .stTextInput>label{color:#fff!important;font-size:.82rem!important;}
.stApp:has(.kle-login-title) .stTextInput>div>div>input{
  background:#fff!important;color:#1a1714!important;caret-color:#1a1714!important;
  border:1px solid #ddd!important;border-radius:3px!important;padding:10px 13px!important;}
.stApp:has(.kle-login-title) .stButton>button{
  background:#fff!important;color:#b5161d!important;border:none!important;box-shadow:0 3px 12px #0003!important;}
.stApp:has(.kle-login-title) [data-testid="stFormSubmitButton"] button{
  background:#fff!important;color:#b5161d!important;border:none!important;
  box-shadow:0 3px 12px #0003!important;font-weight:700!important;
}
.stApp:has(.kle-login-title) .stButton>button p,
.stApp:has(.kle-login-title) .stButton>button span,
.stApp:has(.kle-login-title) [data-testid="stFormSubmitButton"] button p,
.stApp:has(.kle-login-title) [data-testid="stFormSubmitButton"] button span{color:#b5161d!important;}
.stApp:has(.kle-login-title) .stButton>button:hover{background:#f7f3f3!important;}
.stApp:has(.kle-login-title) .st-key-login_student_role button,
.stApp:has(.kle-login-title) .st-key-login_librarian_role button{
  font-size:.9rem!important;min-height:62px!important;border-radius:13px!important;
  background:#b5161d!important;border:1px solid #fff!important;color:#fff!important;
  box-shadow:0 3px 12px #0003!important;
}
.stApp:has(.kle-login-title) .st-key-login_student_role button *,
.stApp:has(.kle-login-title) .st-key-login_librarian_role button *{
  color:#fff!important;opacity:1!important;
}
.stApp:has(.kle-login-title) .st-key-login_student_role button p,
.stApp:has(.kle-login-title) .st-key-login_student_role button p span,
.stApp:has(.kle-login-title) .st-key-login_librarian_role button p,
.stApp:has(.kle-login-title) .st-key-login_librarian_role button p span{
  color:#fff!important;opacity:1!important;
}
.stApp:has(.kle-login-title) .st-key-login_student_role button[data-testid="stBaseButton-primary"],
.stApp:has(.kle-login-title) .st-key-login_librarian_role button[data-testid="stBaseButton-primary"]{
  background:#8a1015!important;border:2px solid #fff!important;
  color:#fff!important;font-weight:700!important;
}
.stApp:has(.kle-login-title) .st-key-login_student_role button:hover,
.stApp:has(.kle-login-title) .st-key-login_librarian_role button:hover{
  background:#8a1015!important;border-color:#fff!important;
}
.stApp:has(.kle-login-title) .st-key-login_student_role button:hover *,
.stApp:has(.kle-login-title) .st-key-login_librarian_role button:hover *{color:#fff!important;}
.kle-login-title{font-size:1.25rem;font-weight:700;color:#fff!important;max-width:560px;}
.notice-board{background:#fff;border-left:6px solid #b5161d;border-radius:6px;
  padding:24px 30px;margin-top:18px;color:#282422;box-shadow:0 6px 20px #0003;}
.notice-list{max-height:180px;overflow-y:auto;border:1px solid #e6e6e6;padding:7px 10px;}
.notice-title{font-size:1rem;color:#292422!important;margin:0 0 8px;font-weight:700;}
.notice-row{padding:7px 5px;border:1px solid #eee;margin:4px 0;color:#c05000!important;
  font-size:.83rem;font-weight:600;background:#fff;border-radius:4px;}
.notice-new{display:inline-flex;background:#1763b4;color:white!important;border-radius:50%;
  width:26px;height:26px;align-items:center;justify-content:center;font-size:.56rem;margin-right:7px;}
.stApp [data-testid="stMarkdownContainer"] .notice-board,
.stApp [data-testid="stMarkdownContainer"] .notice-board *{color:#111!important;}
.stApp [data-testid="stMarkdownContainer"] .notice-board .notice-new{color:#fff!important;}
.notification-card{
  background:#fff;border:1px solid #dedede;border-left:4px solid #b5161d;
  border-radius:8px;padding:12px 15px;margin:8px 0;color:#111!important;
}
.stApp [data-testid="stMarkdownContainer"] .notification-card,
.stApp [data-testid="stMarkdownContainer"] .notification-card *{color:#111!important;}
.notification-card-title{font-size:.9rem;font-weight:700;margin-bottom:5px;}
.notification-card-message{font-size:.83rem;line-height:1.55;white-space:pre-wrap;}
.notification-card-date{font-size:.68rem;color:#444!important;margin-top:7px;}
@media(max-width:800px){
  .stApp [data-testid="stHorizontalBlock"]:has(.kle-login-title){flex-direction:column!important;gap:0!important;}
  .stApp [data-testid="stHorizontalBlock"]:has(.kle-login-title)>[data-testid="stColumn"]{
    width:100%!important;min-width:100%!important;flex:1 1 100%!important;
  }
  .stApp [data-testid="stHorizontalBlock"]:has(.kle-login-title)>[data-testid="stColumn"]:first-child{
    min-height:auto;padding:24px 20px!important;
  }
  .stApp [data-testid="stHorizontalBlock"]:has(.kle-login-title)>[data-testid="stColumn"]:last-child{
    min-height:auto;padding:28px 20px 40px!important;
  }
  .kle-login-brand{margin-bottom:32px;}
}
.tag-pill{display:inline-block;background:rgba(181,22,29,.1);border:1px solid rgba(181,22,29,.22);
  color:#e85b63!important;border-radius:20px;padding:2px 9px;font-size:.68rem;font-weight:500;margin:2px;}
.av-circle{width:42px;height:42px;border-radius:50%;display:flex;align-items:center;
  justify-content:center;font-size:.95rem;font-weight:800;color:#fff!important;flex-shrink:0;}
/* Student portal layout */
.stApp:has(.kle-student-rail){background:#242426!important;}
.stMain .block-container:has(.kle-student-rail){
  padding:8px 14px 24px 248px!important;max-width:none!important;
}
.kle-student-rail{
  position:fixed;left:0;top:0;bottom:0;width:230px;overflow-y:auto;z-index:998;
  background:#b5161d!important;border-right:1px solid #8a1015;color:#fff;
}
.kle-rail-brand{padding:20px 16px 14px;border-bottom:1px solid #34363b;}
.kle-rail-student{padding:16px 14px 14px;border-bottom:1px solid #34363b;}
.kle-rail-avatar{width:52px;height:52px;border-radius:50%;display:flex;align-items:center;
  justify-content:center;color:white;font-size:1.1rem;font-weight:800;flex-shrink:0;}
.kle-rail-policy{padding:15px 14px;border-bottom:1px solid #34363b;}
.kle-rail-policy-title{font-size:.66rem;font-weight:800;letter-spacing:.9px;color:#cbd5e1;
  text-transform:uppercase;margin-bottom:9px;}
.kle-rail-policy-row{font-size:.76rem;color:#cbd5e1;line-height:1.8;}
.kle-student-rail .card-row{border-bottom-color:#252d40;}
.kle-student-rail .info-card{background:#8a1015;border-color:#d04b50;}
.kle-student-hero{
  min-height:132px;padding:25px 30px;margin:0 0 18px;border-radius:18px;
  background:#fff;
  border:1px solid #e2e8f0;
}
.kle-student-hero h1{font-size:1.7rem;line-height:1.2;color:#111!important;margin:0 0 5px;font-weight:800;}
.kle-student-hero .hero-first-name{color:#047857!important;}
.stApp [data-testid="stMarkdownContainer"] .kle-student-hero-sub{font-size:.9rem;color:#333!important;}
.stApp [data-testid="stMarkdownContainer"] .kle-student-hero-usn{display:inline-block;margin-top:12px;padding:5px 14px;border-radius:20px;
  border:1px solid #a7f3d0;background:#ecfdf5;color:#166534!important;
  font-size:.77rem;font-weight:700;letter-spacing:.8px;font-family:monospace;}
.stMain .block-container:has(.kle-student-rail) .stat-card{background:#101a30;border-color:#263451;
  border-radius:14px;padding:18px 20px;min-height:148px;}
.stMain .block-container:has(.kle-student-rail) .stat-card::before{height:2px;}
.stMain .block-container:has(.kle-student-rail) .stat-val{font-size:2rem;}
.stMain .block-container:has(.kle-student-rail) .stat-label{color:#cbd5e1!important;}
.stMain .block-container:has(.kle-student-rail) .stat-sub{color:#94a3b8!important;}
.stMain .block-container:has(.kle-student-rail) .stButton>button{
  background:#101a30!important;border:1px solid #263451!important;box-shadow:none!important;
  color:#cbd5e1!important;border-radius:9px!important;padding:9px 10px!important;
}
.stMain .block-container:has(.kle-student-rail) .stButton>button p,
.stMain .block-container:has(.kle-student-rail) .stButton>button span{color:#cbd5e1!important;}
.stMain .block-container:has(.kle-student-rail) .stButton>button:hover{
  border-color:#10b981!important;background:#0b684e!important;transform:none!important;
}
.stMain .block-container:has(.kle-student-rail) .stButton>button[data-testid="stBaseButton-primary"],
.stMain .block-container:has(.kle-student-rail) .stButton>button[kind="primary"]{
  background:#0b9d73!important;border-color:#0b9d73!important;color:#fff!important;
}
.stMain .block-container:has(.kle-student-rail) .stButton>button[data-testid="stBaseButton-primary"] p,
.stMain .block-container:has(.kle-student-rail) .stButton>button[data-testid="stBaseButton-primary"] span,
.stMain .block-container:has(.kle-student-rail) .stButton>button[kind="primary"] p,
.stMain .block-container:has(.kle-student-rail) .stButton>button[kind="primary"] span{color:#fff!important;}
.stMain .block-container:has(.kle-student-rail)
  [data-testid="stHorizontalBlock"]:last-child>[data-testid="stColumn"]:last-child .stButton>button{
  background:#fff!important;border:3px solid #f5a0aa!important;color:#111827!important;
  box-shadow:0 5px 18px #0004!important;
}
.stMain .block-container:has(.kle-student-rail)
  [data-testid="stHorizontalBlock"]:last-child>[data-testid="stColumn"]:last-child .stButton>button p,
.stMain .block-container:has(.kle-student-rail)
  [data-testid="stHorizontalBlock"]:last-child>[data-testid="stColumn"]:last-child .stButton>button span{
  color:#111827!important;
}
.stMain .block-container:has(.kle-student-rail) .book-card,
.stMain .block-container:has(.kle-student-rail) .info-card{background:#101a30;border-color:#263451;}
.stMain .block-container:has(.kle-student-rail) .book-card.overdue{border-left-color:#ef4444;background:#202224;}
.stMain .block-container:has(.kle-student-rail) .section-title{color:#cbd5e1!important;border-color:#34363b;}
@media(max-width:1000px){
  .kle-student-rail{position:relative;width:auto;top:auto;left:auto;bottom:auto;max-height:none;
    margin:0 0 12px;border:1px solid #34363b;border-radius:12px;}
  .stMain .block-container:has(.kle-student-rail){padding:8px 12px 24px!important;}
  .stMain .block-container:has(.kle-student-rail) [data-testid="stHorizontalBlock"]{
    flex-wrap:wrap;
  }
}
/* Light KLE portal palette for authenticated student and librarian pages. */
.stApp:has(.kle-student-rail),
.stApp:has(.kle-librarian-dashboard){background:#f5f5f5!important;}
.stMain .block-container:has(.kle-student-rail),
.stMain .block-container:has(.kle-librarian-dashboard){
  background:#f5f5f5!important;color:#292929!important;
}
.stMain .block-container:has(.kle-student-rail) .stat-card,
.stMain .block-container:has(.kle-student-rail) .info-card,
.stMain .block-container:has(.kle-student-rail) .book-card,
.stMain .block-container:has(.kle-student-rail) .waiver-card,
.stMain .block-container:has(.kle-student-rail) .pay-panel,
.stMain .block-container:has(.kle-librarian-dashboard) .stat-card,
.stMain .block-container:has(.kle-librarian-dashboard) .info-card,
.stMain .block-container:has(.kle-librarian-dashboard) .book-card,
.stMain .block-container:has(.kle-librarian-dashboard) .waiver-card,
.stMain .block-container:has(.kle-librarian-dashboard) .pay-panel,
.stMain .block-container:has(.kle-librarian-dashboard) .medical-panel{
  background:#fff!important;border-color:#dedede!important;
  box-shadow:0 2px 8px rgba(0,0,0,.08);
}
.stMain .block-container:has(.kle-student-rail) div[style*="background:#1e1a18"],
.stMain .block-container:has(.kle-student-rail) div[style*="background:#292422"],
.stMain .block-container:has(.kle-student-rail) div[style*="background:#101a30"],
.stMain .block-container:has(.kle-librarian-dashboard) div[style*="background:#1e1a18"],
.stMain .block-container:has(.kle-librarian-dashboard) div[style*="background:#292422"],
.stMain .block-container:has(.kle-librarian-dashboard) div[style*="background:#101a30"]{
  background:#fafafa!important;border-color:#e2e2e2!important;
}
.stMain .block-container:has(.kle-student-rail) [data-testid="stMarkdownContainer"] div,
.stMain .block-container:has(.kle-student-rail) [data-testid="stMarkdownContainer"] span,
.stMain .block-container:has(.kle-student-rail) [data-testid="stMarkdownContainer"] p,
.stMain .block-container:has(.kle-librarian-dashboard) [data-testid="stMarkdownContainer"] div,
.stMain .block-container:has(.kle-librarian-dashboard) [data-testid="stMarkdownContainer"] span,
.stMain .block-container:has(.kle-librarian-dashboard) [data-testid="stMarkdownContainer"] p{
  color:#292929!important;
}
.stMain .block-container:has(.kle-student-rail) .kle-student-rail [data-testid="stMarkdownContainer"] *,
.stMain .block-container:has(.kle-student-rail) .kle-student-rail .info-card *,
.stMain .block-container:has(.kle-student-rail) .kle-student-rail .kle-rail-policy-title,
.stMain .block-container:has(.kle-student-rail) .kle-student-rail .kle-rail-policy-row{
  color:#e2e8f0!important;
}
.stMain .block-container:has(.kle-student-rail) .kle-student-rail .card-label{
  color:#f5c5c7!important;
}
.stMain .block-container:has(.kle-student-rail) .book-title,
.stMain .block-container:has(.kle-student-rail) .card-value,
.stMain .block-container:has(.kle-student-rail) .stat-val,
.stMain .block-container:has(.kle-student-rail) .section-title,
.stMain .block-container:has(.kle-librarian-dashboard) .book-title,
.stMain .block-container:has(.kle-librarian-dashboard) .card-value,
.stMain .block-container:has(.kle-librarian-dashboard) .stat-val,
.stMain .block-container:has(.kle-librarian-dashboard) .section-title{
  color:#292929!important;
}
.stMain .block-container:has(.kle-student-rail) .book-author,
.stMain .block-container:has(.kle-student-rail) .book-meta,
.stMain .block-container:has(.kle-student-rail) .card-label,
.stMain .block-container:has(.kle-student-rail) .stat-label,
.stMain .block-container:has(.kle-student-rail) .stat-sub,
.stMain .block-container:has(.kle-librarian-dashboard) .book-author,
.stMain .block-container:has(.kle-librarian-dashboard) .book-meta,
.stMain .block-container:has(.kle-librarian-dashboard) .card-label,
.stMain .block-container:has(.kle-librarian-dashboard) .stat-label,
.stMain .block-container:has(.kle-librarian-dashboard) .stat-sub{
  color:#666!important;
}
.stMain .block-container:has(.kle-student-rail) .kle-student-rail .info-card{
  background:#fff!important;border-color:#e2b7b9!important;
}
.stMain .block-container:has(.kle-student-rail) .kle-student-rail .card-row{
  border-bottom-color:#ead6d7!important;
}
.stMain .block-container:has(.kle-student-rail) .kle-student-rail .card-label{
  color:#8a1015!important;
}
.stMain .block-container:has(.kle-student-rail) .kle-student-rail .card-value{
  color:#292929!important;
}
.stMain .block-container:has(.kle-student-rail) .badge-red,
.stMain .block-container:has(.kle-librarian-dashboard) .badge-red{color:#b5161d!important;}
.stMain .block-container:has(.kle-student-rail) .badge-green,
.stMain .block-container:has(.kle-librarian-dashboard) .badge-green{color:#08784f!important;}
.stMain .block-container:has(.kle-student-rail) .stButton>button,
.stMain .block-container:has(.kle-librarian-dashboard) .stButton>button{
  background:linear-gradient(135deg,#b5161d,#8a1015)!important;
  border-color:#b5161d!important;color:#fff!important;
}
.stMain .block-container:has(.kle-student-rail) .stButton>button p,
.stMain .block-container:has(.kle-student-rail) .stButton>button span,
.stMain .block-container:has(.kle-librarian-dashboard) .stButton>button p,
.stMain .block-container:has(.kle-librarian-dashboard) .stButton>button span{color:#fff!important;}
.stMain .block-container:has(.kle-student-rail) [data-testid="stMetric"],
.stMain .block-container:has(.kle-librarian-dashboard) [data-testid="stMetric"]{
  background:#fff!important;border:1px solid #dedede!important;border-radius:10px!important;
}
.stMain .block-container:has(.kle-student-rail) [data-testid="stMetricLabel"],
.stMain .block-container:has(.kle-student-rail) [data-testid="stMetricLabel"] *,
.stMain .block-container:has(.kle-student-rail) [data-testid="stMetricValue"],
.stMain .block-container:has(.kle-student-rail) [data-testid="stMetricValue"] *{
  color:#292929!important;
}
.stMain .block-container:has(.kle-student-rail) [data-testid="stExpander"]{
  background:#fff!important;border-color:#dedede!important;
}
.stMain .block-container:has(.kle-student-rail) [data-testid="stExpander"] summary,
.stMain .block-container:has(.kle-student-rail) [data-testid="stExpander"] summary *{
  color:#292929!important;
}
.stMain .block-container:has(.kle-student-rail) [data-testid="stDataFrame"],
.stMain .block-container:has(.kle-librarian-dashboard) [data-testid="stDataFrame"],
.stMain .block-container:has(.kle-student-rail) [data-testid="stExpander"],
.stMain .block-container:has(.kle-librarian-dashboard) [data-testid="stExpander"]{
  background:#fff!important;border-color:#dedede!important;
}
.stMain .block-container:has(.kle-student-rail) .stTextInput input,
.stMain .block-container:has(.kle-librarian-dashboard) .stTextInput input{
  background:#fff!important;color:#292929!important;border-color:#ccc!important;
}
/* Override dark tab bar for librarian and student light-mode pages */
.stMain .block-container:has(.kle-librarian-dashboard) .stTabs [data-baseweb="tab-list"],
.stMain .block-container:has(.kle-student-rail) .stTabs [data-baseweb="tab-list"]{
  background:#e8eaed!important;border:1px solid #d0d5dd!important;
}
.stMain .block-container:has(.kle-librarian-dashboard) .stTabs [data-baseweb="tab"],
.stMain .block-container:has(.kle-student-rail) .stTabs [data-baseweb="tab"]{
  color:#475569!important;
}
/* Override waiver-card for librarian dashboard */
.stMain .block-container:has(.kle-librarian-dashboard) .waiver-card{
  background:#fff!important;border-color:#e2e8f0!important;border-left-color:#f59e0b!important;
}
.stMain .block-container:has(.kle-student-rail) .agent-chat-thread{
  background:#fff!important;border:1px solid #dedede!important;color:#292929!important;
}
.stMain .block-container:has(.kle-student-rail) .agent-chat-thread .agent-chat-bubble{
  background:#fff!important;border:1px solid #d6d6d6!important;color:#242424!important;
}
.stMain .block-container:has(.kle-student-rail) .agent-chat-thread .agent-chat-bubble *{
  color:#242424!important;
}
.stMain .block-container:has(.kle-student-rail) .agent-chat-thread .agent-chat-user{
  background:#b5161d!important;border-color:#b5161d!important;color:#fff!important;
}
.stMain .block-container:has(.kle-student-rail) .agent-chat-thread .agent-chat-user *{
  color:#fff!important;
}
.stMain .block-container:has(.kle-student-rail) .agent-chat-thread .agent-chat-time{
  color:#666!important;
}
.stMain .block-container:has(.kle-student-rail) .agent-page-header,
.stMain .block-container:has(.kle-student-rail) .agent-welcome{
  background:#fff!important;border-color:#dedede!important;color:#292929!important;
}
.stMain .block-container:has(.kle-student-rail) .agent-page-header .agent-page-title,
.stMain .block-container:has(.kle-student-rail) .agent-welcome .agent-welcome-title{
  color:#292929!important;
}
.stMain .block-container:has(.kle-student-rail) .agent-page-header .agent-page-meta,
.stMain .block-container:has(.kle-student-rail) .agent-page-header .agent-page-meta *,
.stMain .block-container:has(.kle-student-rail) .agent-welcome .agent-welcome-description{
  color:#555!important;
}
.stMain .block-container:has(.kle-student-rail) .agent-page-header .agent-page-meta b,
.stMain .block-container:has(.kle-student-rail) .agent-page-header .agent-page-meta span{
  color:#b5161d!important;
}
.stMain .block-container:has(.kle-student-rail) .agent-welcome .agent-welcome-fine{
  background:#fff1f2!important;border-color:#f3b7bc!important;color:#8a1015!important;
}
.stApp:has(.kle-student-rail) .st-key-signout,
.stApp:has(.kle-librarian-dashboard) .st-key-lib_signout{
  position:fixed!important;top:14px;right:20px;width:132px;z-index:1002;
}
.stApp:has(.kle-librarian-dashboard) .st-key-lib_signout{top:72px;}
.stApp:has(.kle-student-rail) .st-key-signout button,
.stApp:has(.kle-librarian-dashboard) .st-key-lib_signout button{width:100%;}
/* Light navbar for librarian dashboard */
.stApp:has(.kle-librarian-dashboard) .kle-navbar{
  background:#ffffff!important;border-bottom:3px solid #b5161d!important;
  box-shadow:0 2px 8px rgba(0,0,0,.08);
}
.stApp:has(.kle-librarian-dashboard) .kle-brand-text{color:#1e293b!important;}
.stApp:has(.kle-librarian-dashboard) .kle-navbar [style*="color:#888"],
.stApp:has(.kle-librarian-dashboard) .kle-navbar span{color:#475569!important;}
.stApp:has(.kle-librarian-dashboard) .kle-usn-tag{
  color:#1e293b!important;background:rgba(0,0,0,.06)!important;
}
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# SERVICES
# ==============================================================================
from services.library_service import (
    get_student_by_usn, validate_usn, get_all_students, get_academic_details,
    get_current_loans, get_overdue_books, calculate_fine, get_audit_log,
    get_audit_history, load_json_file, save_json_file,
    AUDIT_LOG_FILE, get_all_books, get_all_loan_due_dates,
    get_student_notifications, mark_student_notifications_read,
    send_due_date_notifications, get_student_transactions,
)
from services.billing import (
    build_active_loan_fine_rows,
    build_upi_payment_uri,
    calculate_daily_fine,
)
from streamlit_autorefresh import st_autorefresh
from services.mongo_service import (
    record_student_login, is_mongo_connected,
    save_librarian_approval, update_librarian_decision,
    get_all_librarian_records, zero_out_student_fine,
    record_fine_payment, get_student_payments,
    get_all_student_logins,
    get_pending_fine_payments, update_fine_payment_decision,
)

_POLICY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "policies.json")
_POLICY     = load_json_file(_POLICY_PATH)
FREE_DAYS   = _POLICY.get("free_days", 10)
RATE_PER_DAY= _POLICY.get("fine_rate_per_day", 2.0)
MAX_PER_BOOK= _POLICY.get("max_fine_per_book", 200.0)
UPI_ID      = os.getenv("UPI_ID", _POLICY.get("upi_id", "9110607686@ibl"))
UPI_NAME    = _POLICY.get("upi_name", "KLE Tech Library")

# ==============================================================================
# SESSION STATE
# ==============================================================================
_defaults = {
    "view": "login", "usn": None, "student": None,
    "login_role": "Student", "librarian_authenticated": False,
    "agent": None, "agent_ready": False, "agent_attempted": False,
    "agent_error": None, "agent_error_details": [], "messages": [],
    "quick_prompt": None, "medical_receipt": None,
    "show_chat": False, "show_pay_panel": False, "active_tab": "library",
    "show_agent": False, "show_qr": False, "show_fine_qr": False, "show_demo_students": False,
}
for k, v in _defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

api_key    = os.getenv("GOOGLE_API_KEY", "")
api_key_ok = bool(api_key) and "your_" not in api_key

if st.session_state.view == "librarian" and not st.session_state.librarian_authenticated:
    st.session_state.view = "login"
    st.session_state.login_role = "Librarian"

if st.session_state.view in {"student", "librarian"}:
    next_midnight = datetime.combine(date.today() + timedelta(days=1), datetime.min.time())
    refresh_ms = max(1_000, int((next_midnight - datetime.now()).total_seconds() * 1_000))
    st_autorefresh(interval=refresh_ms, key="daily_fine_refresh")

# ==============================================================================
# HELPERS
# ==============================================================================
def badge(text, color="green"):
    return f'<span class="badge badge-{color}">{text}</span>'

def days_over(due_str):
    try: return max((date.today() - date.fromisoformat(due_str)).days, 0)
    except: return 0

def initials(name):
    p = name.split()
    return (p[0][0] + (p[-1][0] if len(p) > 1 else "")).upper()

def tnow(): return datetime.now().strftime("%I:%M %p")

def branch_label(usn):
    code = usn[7:10] if len(usn) >= 10 else "---"
    return {"BCS":"CSE","BCI":"CSE (AI+ML)","BEC":"ECE","BME":"Mechanical",
            "BMB":"MBA","BPH":"Physics","BDS":"Data Science","BMA":"Mathematics"}.get(code, code)

def calc_fine_with_free_days(days_overdue):
    """First FREE_DAYS days free; RATE_PER_DAY applies after, capped per book."""
    return calculate_daily_fine(days_overdue, FREE_DAYS, RATE_PER_DAY, MAX_PER_BOOK)

def generate_upi_qr(amount, note="Library Fine"):
    try:
        import qrcode
    except ImportError:
        return None
    upi_string = build_upi_payment_uri(UPI_ID, UPI_NAME, amount, note)
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=8, border=3)
    qr.add_data(upi_string)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#b5161d", back_color="white")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()

def get_all_waiver_records():
    """Merge local audit history with MongoDB's authoritative librarian decisions."""
    records = {
        entry.get("log_id"): dict(entry)
        for entry in get_audit_log()
        if entry.get("log_id")
    }
    for record in get_all_librarian_records():
        log_id = record.get("log_id")
        if not log_id:
            continue
        merged = records.get(log_id, {})
        merged.update(record)
        merged["librarian_approval_status"] = record.get(
            "status", merged.get("librarian_approval_status", "pending")
        )
        records[log_id] = merged
    return sorted(records.values(), key=lambda entry: entry.get("timestamp", ""))

def get_student_total_fine(usn):
    return round(sum(row["outstanding_fine"] for row in get_fine_details(usn)), 2)

def get_fine_details(usn):
    result = calculate_fine(usn)
    if "error" in result:
        return []
    return result.get("fine_details", [])

# ==============================================================================
# NAVBAR
# ==============================================================================
def render_kle_navbar():
    usn = st.session_state.usn or ""
    student = st.session_state.student or {}
    mongo_ok = is_mongo_connected()
    mongo_dot = "🟢" if mongo_ok else "🔴"
    mongo_lbl = "DB Connected" if mongo_ok else "DB Offline"

    if st.session_state.view == "student" and student:
        fine_amt = get_student_total_fine(usn)
        fb = f'<span class="kle-nav-badge">&#8377;{fine_amt:.0f}</span>' if fine_amt > 0 else ""
        loans = get_current_loans(usn)
        od = [l for l in loans if l.get("due_date") and date.fromisoformat(l["due_date"]) < date.today()]
        ob = f'<span class="kle-nav-badge">{len(od)}</span>' if od else ""
        nav = f"""
          <span style="color:#ddd;font-size:.73rem;font-weight:500;padding:5px 9px;border-radius:4px;
            background:{'#b5161d' if st.session_state.active_tab=='library' else 'transparent'};">
            📚 My Library</span>
          <span style="color:#ddd;font-size:.73rem;font-weight:500;padding:5px 9px;border-radius:4px;
            background:{'#b5161d' if st.session_state.active_tab=='loans' else 'transparent'};">
            📖 Loans{ob}</span>
          <span style="color:#ddd;font-size:.73rem;font-weight:500;padding:5px 9px;border-radius:4px;
            background:{'#b5161d' if st.session_state.active_tab=='fines' else 'transparent'};">
            💰 Fines{fb}</span>
          <span style="color:#ddd;font-size:.73rem;font-weight:500;padding:5px 9px;border-radius:4px;
            background:{'#b5161d' if st.session_state.active_tab=='audit' else 'transparent'};">
            📋 Audit</span>"""
        right = f'<span class="kle-usn-tag">{usn}</span><span style="font-size:.68rem;color:#888;margin-left:8px;">{mongo_dot} {mongo_lbl}</span>'
    elif st.session_state.view == "librarian":
        nav = ""
        right = f'<span class="kle-usn-tag">Librarian Panel</span><span style="font-size:.68rem;color:#888;margin-left:8px;">{mongo_dot} {mongo_lbl}</span>'
    else:
        nav = ""
        right = f'<span style="font-size:.68rem;color:#888;">{mongo_dot} {mongo_lbl}</span>'

    st.markdown(f"""
    <div class="kle-navbar">
      <div class="kle-brand">
        <div style="font-size:1.4rem;">📚</div>
        <div>
          <div class="kle-brand-text">KLE Technological University</div>
          <div style="font-size:.6rem;color:#888;">Library &amp; Learning Resource Agent</div>
        </div>
      </div>
      <div style="display:flex;align-items:center;gap:3px;">{nav}</div>
      <div style="display:flex;align-items:center;gap:6px;">{right}</div>
    </div>
    """, unsafe_allow_html=True)

# ==============================================================================
# AGENT INIT
# ==============================================================================
def init_agent(usn, student):
    if st.session_state.agent_ready or st.session_state.agent_attempted:
        return
    st.session_state.agent_attempted = True
    with st.spinner("Preparing AI assistant..."):
        try:
            from agent.agent import LibraryAgent, ALL_TOOLS, SYSTEM_PROMPT
            from langchain_google_genai import ChatGoogleGenerativeAI
            from langchain_core.messages import HumanMessage
            from langchain.agents import create_agent

            model_candidates = [
                "gemini-3.8-flash",       # current primary (Jun 2026+)
                "gemini-3.5-flash-lite",  # lightweight fallback
                "gemini-3.1-flash-lite",  # older lite fallback
            ]
            override = os.getenv("GEMINI_MODEL", "")
            if override:
                model_candidates = [override] + [m for m in model_candidates if m != override]

            ag = None; working_model = None; all_errors = []
            for model_name in model_candidates:
                try:
                    llm = ChatGoogleGenerativeAI(
                        model=model_name, google_api_key=api_key,
                        temperature=0.2, request_timeout=15,
                    )
                    # Probe the model before committing — catches 404s immediately
                    from langchain_core.messages import HumanMessage as _HM
                    llm.invoke([_HM(content="hi")])
                    agent_graph = create_agent(model=llm, tools=ALL_TOOLS, system_prompt=SYSTEM_PROMPT)
                    context_msg = (
                        f"Student USN: {usn}. Name: {student['name']}, "
                        f"Program: {student['program']}, Year: {student.get('year','N/A')}, "
                        f"Semester: {student.get('semester','N/A')}, "
                        f"Standing: {student.get('academic_standing','N/A')}. "
                        f"Fine policy: First {FREE_DAYS} days after due date are FREE, "
                        f"then Rs{RATE_PER_DAY}/day (max Rs{MAX_PER_BOOK}/book). "
                        f"Payment UPI: {UPI_ID}. "
                        f"For medical waiver W2: student uploads receipt, librarian approves, fine becomes zero. "
                        f"Use USN {usn} for all tool calls."
                    )
                    ag = LibraryAgent.__new__(LibraryAgent)
                    ag.agent = agent_graph
                    ag._llm = llm
                    ag._model_name = model_name
                    ag._model_candidates = model_candidates
                    ag.chat_history = [HumanMessage(content=context_msg)]
                    ag.current_usn = usn
                    ag.verbose = False
                    working_model = model_name
                    break
                except Exception as e:
                    all_errors.append(f"{model_name}: {str(e)[:80]}")
                    continue

            if ag is None:
                st.session_state.agent = None
                st.session_state.agent_ready = False
                st.session_state.agent_error = "AI assistant could not be initialized."
                st.session_state.agent_error_details = all_errors
            else:
                st.session_state.agent = ag
                st.session_state.agent_ready = True
                st.session_state.agent_error = None
                st.session_state.agent_error_details = []
                fname = student["name"].split()[0]
                fine_now = get_student_total_fine(usn)
                fine_note = (
                    f"\n\nYou have an outstanding fine of Rs{fine_now:.2f}. "
                    f"First {FREE_DAYS} days after due date are free, then Rs{RATE_PER_DAY}/day. "
                    f"Pay via UPI: {UPI_ID}"
                ) if fine_now > 0 else ""
                st.session_state.messages.append({
                    "role": "agent",
                    "content": (
                        f"Hey **{fname}**! I'm your KLE Library AI assistant "
                        f"*(powered by `{working_model}`)*.{fine_note}\n\n"
                        "Ask me about loans, fines, waivers, payment, transactions, or book recommendations!"
                    ),
                    "time": tnow(),
                })
                st.rerun()
        except Exception as e:
            st.session_state.agent_error = f"Agent init failed: {str(e)[:200]}"
            st.session_state.agent_ready = False

# ==============================================================================
# RENDER NAVBAR
# ==============================================================================
if st.session_state.view == "librarian":
    render_kle_navbar()

# ==============================================================================
# VIEW: LOGIN
# ==============================================================================
if st.session_state.view == "login":
    col_left, col_right = st.columns([1.5, 1], gap="small")

    with col_left:
        bl, bt = st.columns([1, 7], vertical_alignment="center")
        with bl:
            st.image(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png"), width=90)
        with bt:
            st.markdown('<div style="font-size:1.25rem;font-weight:700;color:#fff;line-height:1.3;">KLE Technological University,<br>Hubballi</div>', unsafe_allow_html=True)
        st.markdown('<div style="height:58px"></div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="kle-login-welcome">
        <h2>Welcome to KLETECH</h2>
        <p>KLE Technological University (KLE Tech) has its roots in B. V. Bhoomaraddi College of Engineering and Technology,
        Hubli (BVB), one of the premier engineering institutions of Karnataka. The founding organization KLE Society,
        Belgaum, established BVB college in 1947 with an aspiration of creating an institution that would lay the
        foundation of modern engineering education in northern region of Karnataka.</p>
        
        </div>
        <div class="notice-board">
          <div class="notice-title">Notice Board</div>
          <div class="notice-list">
            <div class="notice-row"><span class="notice-new">NEW</span>Library fine policy: first 10 overdue days are free; then ₹2/day per book</div>
            <div class="notice-row"><span class="notice-new">NEW</span>Fine payment by exact-amount UPI QR is available</div>
            <div class="notice-row"><span class="notice-new">NEW</span>Medical waiver requests require a receipt and librarian approval</div>
            <div class="notice-row"><span class="notice-new">NEW</span>Library timings and rules - Odd Term 2026</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    with col_right:
        scol, lcol = st.columns(2, gap="small")
        with scol:
            if st.button("🎓  Student", key="login_student_role",
                type="primary" if st.session_state.login_role=="Student" else "secondary",
                use_container_width=True):
                st.session_state.login_role = "Student"; st.rerun()
        with lcol:
            if st.button("👤  Librarian", key="login_librarian_role",
                type="primary" if st.session_state.login_role=="Librarian" else "secondary",
                use_container_width=True):
                st.session_state.login_role = "Librarian"; st.rerun()

        st.markdown('<div class="kle-login-title">Login to Library &amp; Learning<br>Resource Agent</div>', unsafe_allow_html=True)

        if st.session_state.login_role == "Student":
            with st.form("student_login_form", clear_on_submit=False):
                usn_in = st.text_input("USN (Student)", placeholder="Enter your USN", key="usn_input")
                login_spacer, login_button_col = st.columns([1, .45])
                with login_button_col:
                    login_btn = st.form_submit_button("LOGIN", use_container_width=True)
            if login_btn:
                if not usn_in.strip():
                    st.error("Enter your USN to log in.")
                else:
                    usn = usn_in.strip().upper()
                    student = get_student_by_usn(usn)
                    if not student:
                        st.error(f"USN **{usn}** was not found. Check the value or view the demo students below.")
                    else:
                        mongo_saved = record_student_login(usn, student)
                        st.session_state.update({
                            "usn": usn, "student": student, "view": "student", "messages": [],
                            "librarian_authenticated": False, "agent": None,
                            "agent_ready": False, "agent_attempted": False,
                            "agent_error": None, "agent_error_details": [],
                            "show_chat": False, "show_pay_panel": False, "active_tab": "library",
                            "show_fine_qr": False,
                            "mongo_login_saved": mongo_saved,
                        })
                        st.rerun()
            st.markdown('<div style="height:24px"></div>', unsafe_allow_html=True)
            if st.button("View demo students", key="demo_students", use_container_width=False):
                st.session_state.show_demo_students = not st.session_state.show_demo_students
                st.rerun()
            if st.session_state.show_demo_students:
                all_s = get_all_students()
                st.dataframe(pd.DataFrame([{
                    "USN": u, "Name": s["name"], "Branch": branch_label(u),
                    "Sem": s.get("semester"), "CGPA": s.get("cgpa"),
                    "Standing": s.get("academic_standing","").capitalize(),
                    "Fine (Rs)": get_student_total_fine(u),
                } for u, s in all_s.items()]), use_container_width=True, hide_index=True)
                st.caption("For this demo, student login uses the USN only; student passwords/DOBs are not configured.")
        else:
            with st.form("librarian_login_form", clear_on_submit=False):
                lib_user = st.text_input("Username", placeholder="KLETECH username", key="librarian_username")
                lib_pass = st.text_input("Password", type="password", key="librarian_password")
                login_spacer, login_button_col = st.columns([1, .45])
                with login_button_col:
                    librarian_login = st.form_submit_button("LOGIN", use_container_width=True)
            st.caption("Use the librarian credentials configured by your administrator.")
            if librarian_login:
                exp_u = os.getenv("LIBRARIAN_USERNAME", "kletech")
                exp_p = os.getenv("LIBRARIAN_PASSWORD", "kletech@123")
                if hmac.compare_digest(lib_user.strip().casefold(), exp_u.casefold()) and hmac.compare_digest(lib_pass, exp_p):
                    st.session_state.update({"view":"librarian","librarian_authenticated":True,"student":None,"usn":None})
                    st.rerun()
                else:
                    st.error("Incorrect credentials.")

# ==============================================================================
# VIEW: STUDENT DASHBOARD
# ==============================================================================
elif st.session_state.view == "student":
    usn = st.session_state.usn
    student = st.session_state.student
    if not st.session_state.get("mongo_login_saved", True):
        st.warning("MongoDB is unavailable, so this session is using local demo data and the login was not saved. Configure MONGODB_URI to enable login and activity persistence.")
    acad = get_academic_details(usn) or {}
    loans = get_current_loans(usn)
    overdue = [l for l in loans if l.get("due_date") and date.fromisoformat(l["due_date"]) < date.today()]
    fine_amt = get_student_total_fine(usn)
    fine_details = get_fine_details(usn)
    cgpa = acad.get("cgpa", student.get("cgpa", "0"))
    books = get_all_books()
    loan_fine_rows = build_active_loan_fine_rows(
        loans, fine_details, books, date.today(), FREE_DAYS
    )
    fname = student["name"].split()[0]
    hour = datetime.now().hour
    greet = "Good morning" if hour < 12 else ("Good afternoon" if hour < 17 else "Good evening")
    color = student.get("avatar_color", "#b5161d")
    av_txt = initials(student["name"])
    standing = student.get("academic_standing", "good")
    sl = "Good" if standing == "good" else "Probation"
    safe_name = escape(str(student.get("name", "Student")))
    safe_first_name = escape(fname)
    safe_usn = escape(str(usn))
    safe_program = escape(str(student.get("program", "")))
    safe_department = escape(str(student.get("department", "")))
    avatar_color = student.get("avatar_color", "#6366f1")
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(avatar_color)):
        avatar_color = "#6366f1"
    safe_cgpa = escape(str(cgpa))
    branch = escape(branch_label(usn))
    database_status = "MongoDB Connected" if is_mongo_connected() else "MongoDB Offline"
    database_dot = "#10b981" if database_status.endswith("Connected") else "#f59e0b"

    st.markdown(f"""
    <aside class="kle-student-rail">
      <div class="kle-rail-brand">
        <div style="display:flex;align-items:center;gap:10px;">
          <div style="font-size:1.35rem;">📚</div>
          <div><div style="font-size:.88rem;font-weight:800;color:#f1f5f9;">KLE Library</div>
            <div style="font-size:.69rem;color:#cbd5e1;">AI Learning Agent</div></div>
        </div>
        <div style="font-size:.68rem;color:#cbd5e1;margin-top:12px;">
          <span style="color:{database_dot};">●</span> {database_status}
        </div>
      </div>
      <div class="kle-rail-student">
        <div style="display:flex;align-items:center;gap:11px;margin-bottom:14px;">
          <div class="kle-rail-avatar" style="background:{avatar_color};">{av_txt}</div>
          <div><div style="font-size:.88rem;font-weight:700;color:#f1f5f9;">{safe_name}</div>
            <div style="font-size:.67rem;color:#cbd5e1;">{safe_usn}</div></div>
        </div>
        <div class="info-card" style="padding:8px 12px;margin:0;">
          <div class="card-row"><span class="card-label">Branch</span><span class="card-value">{branch}</span></div>
          <div class="card-row"><span class="card-label">Yr / Sem</span><span class="card-value">Y{escape(str(student.get("year", "?")))} · S{escape(str(student.get("semester", "?")))}</span></div>
          <div class="card-row"><span class="card-label">CGPA</span><span class="card-value">{safe_cgpa}</span></div>
          <div class="card-row"><span class="card-label">Standing</span><span class="card-value">● {escape(sl)}</span></div>
        </div>
      </div>
      <div class="kle-rail-policy">
        <div class="kle-rail-policy-title">Waiver Policy</div>
        <div class="kle-rail-policy-row">W1 · First-time → 100%</div>
        <div class="kle-rail-policy-row">W2 · Medical → 100% (librarian approval)</div>
        <div class="kle-rail-policy-row">W3 · Fine under ₹50 → 50%</div>
        <div class="kle-rail-policy-row">W4 · Good standing → 25%</div>
        <div style="font-size:.68rem;color:#f59e0b;margin-top:7px;">⚠ Waivers above ₹500 require librarian approval</div>
      </div>
    </aside>
    """, unsafe_allow_html=True)

    # Profile Hero
    st.markdown(f"""
    <div class="kle-student-hero">
      <h1>{greet}, <span class="hero-first-name">{safe_first_name}</span>! 👋</h1>
      <div class="kle-student-hero-sub">{safe_program} · {safe_department}</div>
      <span class="kle-student-hero-usn">{safe_usn}</span>
    </div>
    """, unsafe_allow_html=True)

    # Stat Cards
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(f'''<div class="stat-card green"><div class="stat-icon">📖</div>
          <div class="stat-val">{len(loans)}</div><div class="stat-label">Borrowed</div>
          <div class="stat-sub">Currently checked out</div></div>''', unsafe_allow_html=True)
    with m2:
        oc = "red" if overdue else "green"
        st.markdown(f'''<div class="stat-card {oc}"><div class="stat-icon">{"⚠️" if overdue else "✅"}</div>
          <div class="stat-val">{len(overdue)}</div><div class="stat-label">Overdue</div>
          <div class="stat-sub">{"Return ASAP!" if overdue else "All on time"}</div></div>''', unsafe_allow_html=True)
    with m3:
        fc = "red" if fine_amt else "green"
        st.markdown(f'''<div class="stat-card {fc}"><div class="stat-icon">💰</div>
          <div class="stat-val">&#8377;{fine_amt:.0f}</div><div class="stat-label">Fine Due</div>
          <div class="stat-sub">{"Pay via UPI" if fine_amt else "No fines"}</div></div>''', unsafe_allow_html=True)
    with m4:
        pc = "blue" if float(str(cgpa).replace("—","0")) >= 8.5 else "amber"
        st.markdown(f'''<div class="stat-card {pc}"><div class="stat-icon">🎓</div>
          <div class="stat-val">{cgpa}</div><div class="stat-label">CGPA</div>
          <div class="stat-sub">Rank {acad.get("rank_in_class","?")} of {acad.get("class_strength","?")}</div></div>''', unsafe_allow_html=True)

    st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)

    # Tab navigation
    nb1,nb2,nb3,nb4,nb5,nb6 = st.columns([1.25,1,1,1,1,1])
    with nb1:
        if st.button("💬 Chat with Agent", use_container_width=True, key="tab_agent",
            type="primary" if st.session_state.show_agent else "secondary"):
            st.session_state.show_agent = True
            st.rerun()
    with nb2:
        if st.button("📚 My Library", use_container_width=True, key="tab_library",
            type="primary" if st.session_state.active_tab == "library" else "secondary"):
            st.session_state.active_tab="library"; st.rerun()
    with nb3:
        if st.button("📖 Current Loans", use_container_width=True, key="tab_loans",
            type="primary" if st.session_state.active_tab == "loans" else "secondary"):
            st.session_state.active_tab="loans"; st.rerun()
    with nb4:
        if st.button("💰 Fines & Pay", use_container_width=True, key="tab_fines",
            type="primary" if st.session_state.active_tab == "fines" else "secondary"):
            st.session_state.active_tab="fines"; st.rerun()
    with nb5:
        if st.button("📋 Audit Log", use_container_width=True, key="tab_audit",
            type="primary" if st.session_state.active_tab == "audit" else "secondary"):
            st.session_state.active_tab="audit"; st.rerun()
    with nb6:
        if st.button("🔔 Notifications", use_container_width=True, key="tab_notify",
            type="primary" if st.session_state.active_tab == "notifications" else "secondary"):
            st.session_state.active_tab="notifications"; st.rerun()
    # Sign out — separate row, right-aligned
    so_sp, so_btn = st.columns([5,1])
    with so_btn:
        st.markdown('<div class="btn-danger2">', unsafe_allow_html=True)
        if st.button("🚪 Sign Out", use_container_width=True, key="signout"):
            for k in ["view","usn","student","agent","agent_ready","agent_attempted",
                      "agent_error","agent_error_details","messages","quick_prompt","show_agent","show_fine_qr"]:
                st.session_state[k] = "login" if k=="view" else ([] if k=="messages" else (False if k in {"show_agent", "show_fine_qr"} else None))
            st.session_state.librarian_authenticated = False
            st.session_state.login_role = "Student"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)
    st.divider()

    # ========== TAB: MY LIBRARY ==========
    if st.session_state.active_tab == "library":
        la, lb = st.columns([1, 2])
        with la:
            ft = badge("First-Timer","blue") if student.get("first_time_offender") else ""
            sl_badge = badge("Good","green") if standing=="good" else badge("Probation","red")
            st.markdown(f"""
            <div class="info-card">
              <div style="display:flex;align-items:center;gap:9px;margin-bottom:10px;">
                <div class="av-circle" style="background:{color};">{av_txt}</div>
                <div>
                  <div style="font-weight:700;font-size:.9rem;color:#f1f5f9;">{student["name"]}</div>
                  <div style="font-size:.66rem;color:#475569;font-family:monospace;">{usn}</div>
                  <div style="margin-top:3px;">{sl_badge} {ft}</div>
                </div>
              </div>
              <div class="card-row"><span class="card-label">Program</span><span class="card-value">{student.get("program","")}</span></div>
              <div class="card-row"><span class="card-label">Year/Sem</span><span class="card-value">Y{student.get("year","?")} S{student.get("semester","?")}</span></div>
              <div class="card-row"><span class="card-label">CGPA</span><span class="card-value" style="color:#10b981;">{acad.get("cgpa",student.get("cgpa","?"))}</span></div>
              <div class="card-row"><span class="card-label">Attendance</span><span class="card-value">{acad.get("attendance_pct","?")}%</span></div>
              <div class="card-row"><span class="card-label">Backlogs</span><span class="card-value">{acad.get("backlogs",0)}</span></div>
              <div class="card-row"><span class="card-label">Email</span><span class="card-value" style="font-size:.7rem;">{student.get("email","")}</span></div>
            </div>""", unsafe_allow_html=True)
            subjs = acad.get("subjects",[])
            if subjs:
                st.markdown('<div class="section-title">Current Subjects</div>', unsafe_allow_html=True)
                sh = "".join(f'<div style="font-size:.75rem;color:#94a3b8;padding:3px 0;border-bottom:1px solid #2e2826;">· {s}</div>' for s in subjs)
                st.markdown(f'<div class="info-card" style="padding:10px 12px;">{sh}</div>', unsafe_allow_html=True)
            interests = student.get("interests",[])
            if interests:
                st.markdown('<div class="section-title">Interests</div>', unsafe_allow_html=True)
                tags = "".join(f'<span class="tag-pill">{i}</span>' for i in interests)
                st.markdown(f'<div class="info-card" style="padding:10px 12px;">{tags}</div>', unsafe_allow_html=True)
            st.markdown("""
            <div class="info-card" style="border-left:3px solid #f59e0b;">
              <div style="font-size:.63rem;color:#64748b;font-weight:700;text-transform:uppercase;letter-spacing:1px;margin-bottom:7px;">Waiver Policy</div>
              <div style="font-size:.7rem;line-height:2;">
                <div style="color:#34d399;">W1 &middot; First-time &rarr; 100%</div>
                <div style="color:#34d399;">W2 &middot; Medical &rarr; 100% (Lib. approval)</div>
                <div style="color:#34d399;">W3 &middot; Fine &lt;Rs50 &rarr; 50%</div>
                <div style="color:#34d399;">W4 &middot; Good standing &rarr; 25%</div>
                <div style="color:#b5161d;font-size:.64rem;margin-top:3px;">First 10 days after due date are FREE</div>
              </div>
            </div>""", unsafe_allow_html=True)

        with lb:
            st.markdown('<div class="section-title">Currently Borrowed</div>', unsafe_allow_html=True)
            if not loans:
                st.markdown('<div class="info-card" style="text-align:center;padding:24px;"><div style="font-size:1.6rem;margin-bottom:5px;">📭</div><div style="color:#64748b;font-size:.8rem;">No books currently borrowed</div></div>', unsafe_allow_html=True)
            else:
                for t in loans:
                    bk = books.get(t.get("book_id",""),{})
                    due = t.get("due_date","")
                    today_d = date.today()
                    try:
                        due_date = date.fromisoformat(due)
                        od = max((today_d - due_date).days, 0)
                        is_od = due_date < today_d
                    except:
                        od = 0; is_od = False
                    loan_fine = next(
                        (row for row in fine_details if row["transaction_id"] == t.get("transaction_id")),
                        {},
                    )
                    fine_book = loan_fine.get("outstanding_fine", 0.0)
                    free_d = min(od, FREE_DAYS)
                    charged_d = max(od - FREE_DAYS, 0)
                    cls = "overdue" if is_od else "active"
                    sb = badge(f"⚠ {od}d overdue","red") if is_od else badge("Active","green")
                    ef = f'<span style="color:#e85b63;font-size:.69rem;">Fine: Rs{fine_book:.0f} ({free_d}d free + {charged_d}d x Rs{RATE_PER_DAY})</span>' if is_od else ""
                    borrow_d = t.get("borrow_date","")
                    st.markdown(f"""
                    <div class="book-card {cls}">
                      <div style="display:flex;justify-content:space-between;align-items:flex-start;">
                        <div><div class="book-title">{bk.get("title",t.get("book_id",""))}</div>
                        <div class="book-author">by {bk.get("author","Unknown")}</div></div>
                        <div>{sb}</div>
                      </div>
                      <div class="book-meta">
                        📆 Borrowed: <b style="color:#64748b;">{borrow_d}</b>
                        &nbsp;&middot;&nbsp; 📅 Due: <b style="color:#94a3b8;">{due}</b>
                        &nbsp;&middot;&nbsp; Today: <b style="color:#64748b;">{date.today().isoformat()}</b>
                        &nbsp;&middot;&nbsp; {ef}
                      </div>
                    </div>""", unsafe_allow_html=True)

            st.markdown('<div class="section-title" style="margin-top:14px;">Fine Summary</div>', unsafe_allow_html=True)
            if fine_amt == 0:
                st.markdown('<div class="info-card" style="text-align:center;padding:14px;"><span style="color:#10b981;font-size:.86rem;font-weight:600;">No outstanding fines!</span></div>', unsafe_allow_html=True)
            st.markdown(f"""
            <div class="info-card" style="border-left:3px solid #b5161d;">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
                <span style="font-weight:700;color:#f1f5f9;">Outstanding Fine</span>
                <span style="font-size:1.2rem;font-weight:900;color:#e85b63;">&#8377;{fine_amt:.2f}</span>
              </div>
              <div style="font-size:.7rem;color:#64748b;">First {FREE_DAYS} days FREE &middot; then Rs{RATE_PER_DAY}/day per book &middot; max Rs{MAX_PER_BOOK}/book</div>
            </div>""", unsafe_allow_html=True)
            if loan_fine_rows:
                st.dataframe(pd.DataFrame([{
                    "Book": row["book_title"],
                    "Days Overdue": row["days_overdue"],
                    "Free Days": row["free_days_used"],
                    "Chargeable": row["chargeable_days"],
                    "Fine (Rs)": row["outstanding_fine"],
                } for row in loan_fine_rows]), use_container_width=True, hide_index=True)

    # ========== TAB: CURRENT LOANS ==========
    elif st.session_state.active_tab == "loans":
        st.markdown('<div class="section-title">All Active Loans</div>', unsafe_allow_html=True)
        if not loans:
            st.info("No books currently borrowed.")
        else:
            for t in loans:
                bk = books.get(t.get("book_id",""),{})
                due = t.get("due_date","")
                try:
                    due_date = date.fromisoformat(due)
                    od = max((date.today()-due_date).days, 0)
                    is_od = due_date < date.today()
                except:
                    od = 0; is_od = False
                loan_fine = next(
                    (row for row in fine_details if row["transaction_id"] == t.get("transaction_id")),
                    {},
                )
                fb = loan_fine.get("outstanding_fine", 0.0)
                cls = "overdue" if is_od else "active"
                sb = badge(f"⚠ {od}d overdue","red") if is_od else badge("Active","green")
                st.markdown(f"""
                <div class="book-card {cls}">
                  <div style="display:flex;justify-content:space-between;align-items:flex-start;">
                    <div><div class="book-title">{bk.get("title",t.get("book_id",""))}</div>
                    <div class="book-author">by {bk.get("author","Unknown")}</div></div>
                    <div>{sb}</div>
                  </div>
                  <div class="book-meta">📅 Due: <b style="color:#94a3b8;">{due}</b>
                    &nbsp;&middot;&nbsp; TxnID: <code style="font-size:.67rem;color:#64748b;">{t.get("transaction_id","")}</code>
                    {f'&nbsp;&middot;&nbsp;<span style="color:#e85b63;">Fine: Rs{fb:.0f}</span>' if fb>0 else ""}
                  </div>
                </div>""", unsafe_allow_html=True)
        st.markdown('<div class="section-title" style="margin-top:14px;">Borrowing History</div>', unsafe_allow_html=True)
        all_txns = get_student_transactions(usn)
        returned = [t for t in all_txns if t.get("return_date")]
        if not returned:
            st.info("No past borrowing history.")
        else:
            st.dataframe(pd.DataFrame([{
                "Book": books.get(t.get("book_id",""),{}).get("title",t.get("book_id","")),
                "Borrowed": t.get("borrow_date",""), "Due": t.get("due_date",""),
                "Returned": t.get("return_date",""),
                "Status": t.get("status","").replace("_"," ").title(),
                "Fine Paid": "Yes" if t.get("fine_paid") else "No",
            } for t in returned]), use_container_width=True, hide_index=True)

    # ========== TAB: FINES & PAYMENT ==========
    elif st.session_state.active_tab == "fines":
        col_fine, col_qr = st.columns([1.5, 1])
        with col_fine:
            st.markdown('<div class="section-title">Fine Breakdown</div>', unsafe_allow_html=True)
            if fine_amt == 0:
                st.success("No outstanding fines! Great job returning books on time.")
            else:
                st.markdown(f"""
                <div class="info-card" style="border-left:3px solid #b5161d;margin-bottom:10px;">
                  <div style="display:flex;justify-content:space-between;align-items:center;">
                    <div><div style="font-weight:700;font-size:.95rem;color:#f1f5f9;">Outstanding Fine</div>
                    <div style="font-size:.7rem;color:#64748b;margin-top:2px;">
                      First {FREE_DAYS} days FREE &middot; then Rs{RATE_PER_DAY}/day &middot; max Rs{MAX_PER_BOOK}/book</div></div>
                    <div style="font-size:1.7rem;font-weight:900;color:#e85b63;">&#8377;{fine_amt:.2f}</div>
                  </div>
                </div>""", unsafe_allow_html=True)
                for row in loan_fine_rows:
                    od = row["days_overdue"]
                    free = row["free_days_used"]
                    charged = row["chargeable_days"]
                    st.markdown(f"""
                    <div class="book-card {"overdue" if od else "active"}" style="margin-bottom:7px;">
                      <div style="display:flex;justify-content:space-between;">
                        <div><div class="book-title">{row["book_title"]}</div>
                        <div class="book-meta">Due: {row["due_date"]} &middot; {od}d overdue</div></div>
                        <div style="text-align:right;">
                          <div style="font-size:1rem;font-weight:800;color:#e85b63;">Rs{row["outstanding_fine"]:.2f}</div>
                          <div style="font-size:.65rem;color:#64748b;">{free}d free + {charged}d x Rs{RATE_PER_DAY}</div>
                        </div>
                      </div>
                    </div>""", unsafe_allow_html=True)

            # Medical waiver section
            if fine_amt > 0:
                st.markdown('<div class="section-title" style="margin-top:14px;">Medical Waiver (W2)</div>', unsafe_allow_html=True)
                with st.expander("Upload Medical Receipt for W2 Waiver", expanded=False):
                    st.markdown("""
                    <div class="medical-panel">
                      <div style="font-size:.8rem;color:#e85b63;font-weight:600;margin-bottom:5px;">Medical Emergency Waiver (W2)</div>
                      <div style="font-size:.75rem;color:#94a3b8;line-height:1.6;">
                        Admitted to hospital or medical emergency? Upload your receipt/certificate.
                        Librarian will approve and your fine becomes Rs0.
                      </div>
                    </div>""", unsafe_allow_html=True)
                    uploaded = st.file_uploader("Choose file (PDF, JPG, PNG)", type=["pdf","jpg","jpeg","png"],
                        key="receipt_upload_fine", label_visibility="collapsed")
                    if uploaded:
                        file_bytes = uploaded.read()
                        if len(file_bytes) > 5 * 1024 * 1024:
                            st.error("The receipt must be 5 MB or smaller.")
                        else:
                            b64 = base64.b64encode(file_bytes).decode()
                            st.session_state.medical_receipt = {
                                "filename": uploaded.name, "type": uploaded.type,
                                "size_kb": round(len(file_bytes)/1024,1),
                                "b64": b64, "uploaded_at": datetime.now().isoformat(),
                            }
                            st.success(f"Receipt uploaded: {uploaded.name}")
                    elif st.session_state.get("medical_receipt"):
                        r = st.session_state.medical_receipt
                        st.info(f"Current receipt: {r['filename']} ({r['size_kb']} KB)")
                        if st.button("Remove receipt", key="rm_receipt_fine"):
                            st.session_state.medical_receipt = None; st.rerun()
                    if st.session_state.get("medical_receipt"):
                        st.markdown('<div class="btn-success">', unsafe_allow_html=True)
                        if st.button("Submit Medical Waiver Request", use_container_width=True, key="submit_medical"):
                            existing_request = any(
                                (entry.get("usn") or entry.get("student_id")) == usn
                                and entry.get("policy_clause") == "W2"
                                and entry.get("librarian_approval_status") == "pending"
                                for entry in get_all_waiver_records()
                            )
                            if existing_request:
                                st.warning("You already have a medical waiver request awaiting librarian review.")
                                st.stop()
                            import uuid
                            receipt = st.session_state.medical_receipt
                            log_id = f"AL{str(uuid.uuid4())[:8].upper()}"
                            fine_breakdown = [{
                                "transaction_id": row["transaction_id"],
                                "book_id": row["book_id"],
                                "book_title": row["book_title"],
                                "fine_amount": row["outstanding_fine"],
                            } for row in fine_details if row["outstanding_fine"] > 0]
                            entry = {
                                "log_id": log_id, "timestamp": datetime.now().isoformat(),
                                "usn": usn, "student_name": student["name"], "student_id": usn,
                                "fine_amount": fine_amt, "waiver_amount": fine_amt, "amount_after_waiver": 0.0,
                                "fine_breakdown": fine_breakdown,
                                "policy_clause": "W2", "decision": "pending",
                                "librarian_approval_required": True, "librarian_approval_status": "pending",
                                "notes": "Medical waiver request with receipt. Awaiting librarian approval.",
                                "medical_receipt": {
                                    "filename": receipt["filename"], "size_kb": receipt["size_kb"],
                                    "uploaded_at": receipt["uploaded_at"], "type": receipt["type"], "b64": receipt["b64"],
                                },
                            }
                            if not save_librarian_approval(
                                usn=usn, student_name=student["name"], log_id=log_id,
                                fine_amount=fine_amt, waiver_amount=fine_amt,
                                policy_clause="W2", status="pending",
                                notes="Medical waiver with receipt.",
                                medical_receipt=receipt, fine_breakdown=fine_breakdown,
                            ):
                                st.error("The waiver request could not be saved to MongoDB. Please retry after checking the database connection.")
                                st.stop()
                            logs = load_json_file(AUDIT_LOG_FILE)
                            logs.append(entry)
                            save_json_file(AUDIT_LOG_FILE, logs)
                            st.success("Medical waiver request submitted. The librarian can review your receipt; the balance changes only after approval.")
                            st.session_state.medical_receipt = None; st.rerun()
                        st.markdown("</div>", unsafe_allow_html=True)

        with col_qr:
            if fine_amt > 0:
                st.markdown('<div class="section-title">Pay Fine via UPI</div>', unsafe_allow_html=True)
                st.markdown(f"""
                <div class="pay-panel">
                  <div style="font-size:.73rem;color:#888;margin-bottom:3px;">Amount to Pay</div>
                  <div class="pay-amount">&#8377;{fine_amt:.2f}</div>
                  <div class="pay-upi">UPI: {UPI_ID}</div>
                  <div style="font-size:.68rem;color:#888;margin-top:3px;">Payee: {UPI_NAME}</div>
                </div>""", unsafe_allow_html=True)
                st.caption("The fine updates daily. Generate a fresh QR for the current balance before paying.")
                if st.button("Generate QR for current fine", key="generate_fine_qr", use_container_width=True):
                    st.session_state.show_fine_qr = True
                if st.session_state.show_fine_qr:
                    qr_bytes = generate_upi_qr(fine_amt, f"Library Fine {usn}")
                    if qr_bytes:
                        st.image(qr_bytes, caption=f"Scan to Pay Rs{fine_amt:.2f}", use_container_width=True)
                    else:
                        st.info(f"Pay Rs{fine_amt:.2f} to UPI: {UPI_ID}")
                    st.markdown(f"""
                    <div class="upi-steps">
                      <b>Step 1:</b> Open GPay / PhonePe / Paytm<br>
                      <b>Step 2:</b> Send to UPI: <code>{UPI_ID}</code><br>
                      <b>Step 3:</b> Amount: <code>Rs{fine_amt:.2f}</code><br>
                      <b>Step 4:</b> Note: <code>Library Fine {usn}</code>
                    </div>""", unsafe_allow_html=True)
                st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
                upi_ref_in = st.text_input("UPI Transaction reference", placeholder="Enter the reference shown by your UPI app", key="upi_ref")
                st.markdown('<div class="btn-success">', unsafe_allow_html=True)
                if st.button("Submit payment for verification", use_container_width=True, key="mark_paid"):
                    if not upi_ref_in.strip():
                        st.error("Enter the UPI transaction reference before requesting verification.")
                    elif any(
                        payment.get("status") == "pending_verification"
                        for payment in get_student_payments(usn)
                    ):
                        st.warning("A payment claim is already awaiting librarian verification.")
                    elif record_fine_payment(
                        usn, student["name"], fine_amt, upi_ref_in.strip(),
                        fine_breakdown=[{
                            "transaction_id": row["transaction_id"],
                            "book_id": row["book_id"],
                            "book_title": row["book_title"],
                            "due_date": row["due_date"],
                            "fine_amount": row["outstanding_fine"],
                        } for row in fine_details if row["outstanding_fine"] > 0],
                    ):
                        st.success(f"Payment claim for Rs{fine_amt:.2f} submitted. Your balance will update after librarian verification.")
                        st.rerun()
                    else:
                        st.error("The payment claim could not be saved to MongoDB. Please retry after checking the database connection.")
                st.markdown("</div>", unsafe_allow_html=True)
                payments = get_student_payments(usn)
                if payments:
                    st.markdown('<div class="section-title" style="margin-top:14px;">Payment History</div>', unsafe_allow_html=True)
                    for p in payments[:5]:
                        st.markdown(f"""
                        <div class="info-card" style="padding:9px 12px;margin-bottom:5px;">
                          <div style="display:flex;justify-content:space-between;">
                            <div style="font-size:.78rem;color:#e2e8f0;font-weight:600;">Rs{p.get("amount",0):.2f} · {p.get("status","pending")}</div>
                            <div style="font-size:.68rem;color:#64748b;">{str(p.get("paid_at",""))[:16]}</div>
                          </div>
                          {f'<div style="font-size:.68rem;color:#10b981;">Ref: {p.get("upi_ref","")}</div>' if p.get("upi_ref") else ""}
                        </div>""", unsafe_allow_html=True)
            else:
                st.session_state.show_fine_qr = False
                st.markdown("""
                <div class="pay-panel" style="margin-top:20px;">
                  <div style="font-size:2rem;margin-bottom:7px;">🎉</div>
                  <div style="color:#10b981;font-weight:700;">No Fine Due!</div>
                  <div style="font-size:.75rem;color:#64748b;margin-top:5px;">Keep returning books on time.</div>
                </div>""", unsafe_allow_html=True)

    # ========== TAB: AUDIT LOG ==========
    elif st.session_state.active_tab == "audit":
        all_logs = get_all_waiver_records()
        student_logs = [e for e in all_logs if e.get("usn")==usn or e.get("student_id")==usn]
        st.markdown(f'<div class="section-title">Fine Waiver Audit - {student["name"]}</div>', unsafe_allow_html=True)
        if not student_logs:
            st.markdown('<div class="info-card" style="text-align:center;padding:40px;"><div style="font-size:1.8rem;margin-bottom:8px;">📋</div><div style="color:#64748b;">No waiver decisions yet.</div></div>', unsafe_allow_html=True)
        else:
            total_w = sum(e.get("waiver_amount",0) for e in student_logs)
            a1,a2,a3,a4 = st.columns(4)
            a1.metric("Entries",len(student_logs))
            a2.metric("Total Waived",f"Rs{total_w:.2f}")
            a3.metric("Approved",sum(1 for e in student_logs if "approved" in e.get("librarian_approval_status","")))
            a4.metric("Pending",sum(1 for e in student_logs if e.get("librarian_approval_status")=="pending"))
            bmap = {"approved":badge("Approved","green"),"not_required":badge("Auto","green"),
                    "partial_approval":badge("Partial","amber"),"pending":badge("Pending","amber"),
                    "rejected":badge("Rejected","red")}
            for entry in reversed(student_logs):
                status = entry.get("librarian_approval_status","not_required")
                try: ts = datetime.fromisoformat(entry.get("timestamp","")).strftime("%d %b %Y %I:%M %p")
                except: ts = entry.get("timestamp","")
                with st.expander(f"{entry.get('log_id','—')} · {ts} · Clause {entry.get('policy_clause','—')}"):
                    r1,r2 = st.columns(2)
                    with r1:
                        st.markdown(f"**Original Fine:** Rs{entry.get('fine_amount',0):.2f}")
                        st.markdown(f"**Clause:** `{entry.get('policy_clause')}`")
                    with r2:
                        st.markdown(f"**Waiver:** Rs{entry.get('waiver_amount',0):.2f}")
                        st.markdown(f"**Status:** {bmap.get(status,badge(status,'blue'))}", unsafe_allow_html=True)
                    if entry.get("notes"):
                        st.info(f"📝 {entry['notes']}")
                    if status == "approved" and entry.get("policy_clause")=="W2":
                        st.success("Medical waiver approved. Your fine is Rs0.")
                    elif status == "pending":
                        st.warning("Awaiting librarian review.")

    # ========== TAB: NOTIFICATIONS ==========
    elif st.session_state.active_tab == "notifications":
        notifications = get_student_notifications(usn)
        unread = sum(not n.get("is_read",False) for n in notifications)
        st.markdown('<div class="section-title">Notifications</div>', unsafe_allow_html=True)
        if not notifications:
            st.info("No notifications.")
        else:
            st.markdown(
                f'<div class="notification-card"><div class="notification-card-title">'
                f'{unread} unread · {len(notifications)} total</div></div>',
                unsafe_allow_html=True,
            )
            if unread and st.button("Mark all as read", key="mark_notifs_read"):
                mark_student_notifications_read(usn); st.rerun()
            for n in notifications:
                state_label = "New" if not n.get("is_read",False) else "Read"
                title = escape(str(n.get("title", "Library update")))
                message = escape(str(n.get("message", "")))
                created_at = escape(str(n.get("created_at", "")))
                st.markdown(
                    f'<div class="notification-card">'
                    f'<div class="notification-card-title">{title} · {state_label}</div>'
                    f'<div class="notification-card-message">{message}</div>'
                    f'<div class="notification-card-date">{created_at}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

# ==============================================================================
# VIEW: LIBRARIAN DASHBOARD
# ==============================================================================
elif st.session_state.view == "librarian":
    st.markdown("""
    <div class="kle-librarian-dashboard" style="display:flex;align-items:center;gap:10px;padding:18px 22px 6px;">
      <div style="font-size:1.6rem;">👩‍💼</div>
      <div>
        <div style="font-size:1.1rem;font-weight:800;color:#1e293b;">Librarian Control Panel</div>
        <div style="font-size:.76rem;color:#64748b;">Review fine waiver requests &middot; KLE Technological University Library</div>
      </div>
    </div>""", unsafe_allow_html=True)

    all_logs = get_all_waiver_records()
    pending  = [e for e in all_logs if e.get("librarian_approval_status")=="pending"]
    approved = [e for e in all_logs if "approved" in e.get("librarian_approval_status","")]
    partial  = [e for e in all_logs if e.get("librarian_approval_status")=="partial_approval"]
    total_w  = sum(e.get("waiver_amount",0) for e in all_logs if e.get("librarian_approval_status") in ("approved","partial_approval","not_required"))

    l1,l2,l3,l4 = st.columns(4)
    with l1: st.markdown(f'<div class="stat-card {"amber" if pending else "green"}"><div class="stat-icon">⏳</div><div class="stat-val">{len(pending)}</div><div class="stat-label">Pending Review</div></div>', unsafe_allow_html=True)
    with l2: st.markdown(f'<div class="stat-card green"><div class="stat-icon">✅</div><div class="stat-val">{len(approved)}</div><div class="stat-label">Approved</div></div>', unsafe_allow_html=True)
    with l3: st.markdown(f'<div class="stat-card blue"><div class="stat-icon">⚡</div><div class="stat-val">{len(partial)}</div><div class="stat-label">Partial</div></div>', unsafe_allow_html=True)
    with l4: st.markdown(f'<div class="stat-card amber"><div class="stat-icon">💸</div><div class="stat-val">Rs{total_w:.0f}</div><div class="stat-label">Total Waived</div></div>', unsafe_allow_html=True)

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    tp, ta, td, tpay = st.tabs([
        "⏳ Pending Approvals", "📋 All Records", "📅 Due Dates", "💳 Payment Review"
    ])

    with tp:
        if not pending:
            st.markdown('<div class="info-card" style="text-align:center;padding:44px;"><div style="font-size:2rem;margin-bottom:8px;">🎉</div><div style="color:#10b981;font-weight:600;">All caught up!</div></div>', unsafe_allow_html=True)
        for entry in pending:
            usn_e = entry.get("usn") or entry.get("student_id","")
            s_e = get_student_by_usn(usn_e) if usn_e else {}
            log_id = entry.get("log_id","")
            try: ts = datetime.fromisoformat(entry.get("timestamp","")).strftime("%d %b %Y %I:%M %p")
            except: ts = entry.get("timestamp","")
            is_medical = entry.get("policy_clause")=="W2"
            st.markdown(f"""
            <div class="waiver-card">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:10px;">
                <div>
                  <div style="font-weight:800;font-size:.92rem;color:#1e293b;">{entry.get("student_name","Unknown")}</div>
                  <div style="font-size:.68rem;color:#64748b;font-family:monospace;">{usn_e} · {s_e.get("program","") if s_e else ""}</div>
                  <div style="font-size:.65rem;color:#475569;margin-top:1px;">{ts}</div>
                </div>
                {badge("Pending","amber")}
              </div>
              <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin-bottom:8px;">
                <div style="background:#f0f2f5;border:1px solid #e2e8f0;border-radius:7px;padding:7px 9px;">
                  <div style="font-size:.62rem;color:#64748b;margin-bottom:1px;">Fine</div>
                  <div style="font-weight:700;color:#b5161d;">Rs{entry.get("fine_amount",0):.2f}</div></div>
                <div style="background:#f0f2f5;border:1px solid #e2e8f0;border-radius:7px;padding:7px 9px;">
                  <div style="font-size:.62rem;color:#64748b;margin-bottom:1px;">Waiver Req</div>
                  <div style="font-weight:700;color:#d97706;">Rs{entry.get("waiver_amount",0):.2f}</div></div>
                <div style="background:#f0f2f5;border:1px solid #e2e8f0;border-radius:7px;padding:7px 9px;">
                  <div style="font-size:.62rem;color:#64748b;margin-bottom:1px;">Clause</div>
                  <div style="font-weight:700;color:#059669;">{entry.get("policy_clause","—")}</div></div>
                <div style="background:#f0f2f5;border:1px solid #e2e8f0;border-radius:7px;padding:7px 9px;">
                  <div style="font-size:.62rem;color:#64748b;margin-bottom:1px;">Standing</div>
                  <div style="font-weight:700;color:#334155;">{s_e.get("academic_standing","—").capitalize() if s_e else "—"}</div></div>
              </div>
              {f'<div style="font-size:.73rem;color:#475569;background:#f8f9fa;border:1px solid #e2e8f0;border-radius:6px;padding:6px 9px;margin-bottom:7px;">📝 {entry.get("notes","")}</div>' if entry.get("notes") else ""}
            </div>""", unsafe_allow_html=True)

            receipt = entry.get("medical_receipt")
            if receipt:
                st.markdown(f"""
                <div style="background:#fff8ee;border:1px solid rgba(245,158,11,.4);border-left:3px solid #f59e0b;
                     border-radius:9px;padding:12px 14px;margin-bottom:9px;">
                  <div style="display:flex;align-items:center;gap:7px;margin-bottom:7px;">
                    <span style="font-size:1rem;">📎</span>
                    <span style="font-weight:700;font-size:.82rem;color:#1e293b;">Medical Receipt</span>
                    <span style="background:rgba(245,158,11,.12);border:1px solid rgba(245,158,11,.25);
                           color:#d97706;font-size:.63rem;padding:2px 7px;border-radius:20px;">W2 Evidence</span>
                  </div>
                  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:7px;">
                    <div style="background:#f5f5f5;border:1px solid #e2e8f0;border-radius:6px;padding:6px 8px;">
                      <div style="font-size:.6rem;color:#64748b;">Filename</div>
                      <div style="font-size:.73rem;color:#334155;font-weight:600;word-break:break-all;">{receipt["filename"]}</div></div>
                    <div style="background:#f5f5f5;border:1px solid #e2e8f0;border-radius:6px;padding:6px 8px;">
                      <div style="font-size:.6rem;color:#64748b;">Size</div>
                      <div style="font-size:.73rem;color:#059669;font-weight:700;">{receipt["size_kb"]} KB</div></div>
                    <div style="background:#f5f5f5;border:1px solid #e2e8f0;border-radius:6px;padding:6px 8px;">
                      <div style="font-size:.6rem;color:#64748b;">Uploaded</div>
                      <div style="font-size:.73rem;color:#475569;">{receipt["uploaded_at"]}</div></div>
                  </div>
                </div>""", unsafe_allow_html=True)
                if receipt.get("b64"):
                    if receipt.get("type","").startswith("image"):
                        st.image(base64.b64decode(receipt["b64"]), caption=f"Medical Receipt: {receipt['filename']}", use_container_width=True)
                    else:
                        href = f"data:{receipt['type']};base64,{receipt['b64']}"
                        st.markdown(f'<a href="{href}" download="{receipt["filename"]}" style="display:inline-block;background:#f0f2f5;border:1px solid #cbd5e1;color:#334155;font-size:.77rem;padding:7px 14px;border-radius:7px;text-decoration:none;margin-bottom:7px;">⬇️ Download {receipt["filename"]}</a>', unsafe_allow_html=True)
            elif is_medical:
                st.markdown('<div style="background:rgba(181,22,29,.06);border:1px solid rgba(181,22,29,.2);border-radius:7px;padding:9px 12px;margin-bottom:7px;font-size:.75rem;color:#e85b63;">W2 Medical waiver - no receipt yet. Student should upload before approval.</div>', unsafe_allow_html=True)

            bc1, bc2, bc3 = st.columns(3)
            with bc1:
                st.markdown('<div class="btn-success">', unsafe_allow_html=True)
                if st.button("Approve Full", key=f"a_{log_id}",
                    disabled=is_medical and not (receipt and receipt.get("b64"))):
                    logs = load_json_file(AUDIT_LOG_FILE)
                    approved_amount = float(entry.get("fine_amount", 0) or 0)
                    if not update_librarian_decision(
                        log_id, "approved", "Full waiver approved.",
                        waiver_amount=approved_amount, amount_after_waiver=0.0,
                    ):
                        st.error("Could not save the approval to MongoDB. No decision was applied.")
                        st.stop()
                    for lg in logs:
                        if lg.get("log_id")==log_id:
                            lg.update({"librarian_approval_status":"approved","waiver_amount":approved_amount,"amount_after_waiver":0.0,"decision":"full_waiver","decision_at":datetime.now().isoformat()})
                            lg["notes"] = (lg.get("notes") or "") + " | Librarian: Full waiver approved."
                    save_json_file(AUDIT_LOG_FILE, logs)
                    usn_target = entry.get("usn") or entry.get("student_id","")
                    if usn_target and not zero_out_student_fine(usn_target, log_id):
                        st.warning("The waiver is approved, but the student profile flag was not updated.")
                    st.success("Full waiver approved! Student fine is Rs0."); st.rerun()
                st.markdown("</div>", unsafe_allow_html=True)
            with bc2:
                st.markdown('<div class="btn-warn">', unsafe_allow_html=True)
                if st.button("Partial 50%", key=f"p_{log_id}",
                    disabled=is_medical and not (receipt and receipt.get("b64"))):
                    logs = load_json_file(AUDIT_LOG_FILE)
                    orig = float(entry.get("fine_amount", 0) or 0)
                    nw = round(orig * .5, 2)
                    if not update_librarian_decision(
                        log_id, "partial_approval", "50% partial waiver.",
                        waiver_amount=nw, amount_after_waiver=round(orig - nw, 2),
                    ):
                        st.error("Could not save the partial approval to MongoDB. No decision was applied.")
                        st.stop()
                    for lg in logs:
                        if lg.get("log_id")==log_id:
                            lg.update({"librarian_approval_status":"partial_approval","waiver_amount":nw,"amount_after_waiver":round(orig-nw,2),"decision":"partial_waiver","decision_at":datetime.now().isoformat()})
                            lg["notes"] = (lg.get("notes") or "") + f" | 50% partial (Rs{nw})."
                    save_json_file(AUDIT_LOG_FILE, logs)
                    st.success("Partial waiver applied!"); st.rerun()
                st.markdown("</div>", unsafe_allow_html=True)
            with bc3:
                st.markdown('<div class="btn-danger2">', unsafe_allow_html=True)
                if st.button("Reject", key=f"r_{log_id}"):
                    logs = load_json_file(AUDIT_LOG_FILE)
                    orig = float(entry.get("fine_amount", 0) or 0)
                    if not update_librarian_decision(
                        log_id, "rejected", "Request rejected.",
                        waiver_amount=0.0, amount_after_waiver=orig,
                    ):
                        st.error("Could not save the rejection to MongoDB. No decision was applied.")
                        st.stop()
                    for lg in logs:
                        if lg.get("log_id")==log_id:
                            lg.update({"librarian_approval_status":"rejected","waiver_amount":0.0,"amount_after_waiver":orig,"decision":"no_waiver"})
                            lg["notes"] = (lg.get("notes") or "") + " | Rejected."
                    save_json_file(AUDIT_LOG_FILE, logs)
                    st.warning("Waiver rejected."); st.rerun()
                st.markdown("</div>", unsafe_allow_html=True)
            st.markdown("---")

    with ta:
        if not all_logs:
            st.info("No audit records yet.")
        else:
            bmap_t = {"approved":"Approved","not_required":"Auto","partial_approval":"Partial","pending":"Pending","rejected":"Rejected"}
            rows = []
            for e in reversed(all_logs):
                try: ts = datetime.fromisoformat(e.get("timestamp","")).strftime("%d %b %Y %H:%M")
                except: ts = e.get("timestamp","")
                rows.append({"Log ID":e.get("log_id"),"Date":ts,"USN":e.get("usn") or e.get("student_id"),
                    "Name":e.get("student_name"),"Fine":e.get("fine_amount",0),"Waiver":e.get("waiver_amount",0),
                    "Final":e.get("amount_after_waiver",0),"Clause":e.get("policy_clause"),
                    "Status":bmap_t.get(e.get("librarian_approval_status",""),e.get("librarian_approval_status",""))})
            st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    with td:
        due_rows = get_all_loan_due_dates()
        overdue_30 = [l for l in due_rows if l["days_overdue"]>=30]
        st.markdown('<div class="section-title">All Active Loans</div>', unsafe_allow_html=True)
        st.caption(f"{len(due_rows)} active loans · {len(overdue_30)} overdue >=30 days")
        if due_rows:
            st.dataframe(pd.DataFrame([{
                "Student":l["student_name"],"USN":l["usn"],"Book":l["book_title"],
                "Due":l.get("due_date",""),"Days Overdue":l["days_overdue"],
                "Fine (Rs, 10d free)":calc_fine_with_free_days(l["days_overdue"]),
            } for l in due_rows]), use_container_width=True, hide_index=True)
        else:
            st.info("No active loans.")
        if st.button(f"Send reminders to {len({l['usn'] for l in overdue_30})} eligible students",
            key="send_due_reminders", disabled=not overdue_30, use_container_width=True):
            result = send_due_date_notifications(min_days_overdue=30)
            st.success(f"Sent {result['sent_count']} reminders."); st.rerun()

    with tpay:
        pending_payments = get_pending_fine_payments()
        if not pending_payments:
            st.info("No UPI payment claims are waiting for verification.")
        for payment in pending_payments:
            payment_id = payment.get("payment_id", "")
            st.markdown(
                f"**{payment.get('student_name', 'Unknown')}** · "
                f"`{payment.get('usn', '')}` · ₹{float(payment.get('amount', 0)):.2f}"
            )
            st.caption(
                f"UPI reference: {payment.get('upi_ref') or 'not provided'} · "
                f"Submitted: {payment.get('paid_at', '')}"
            )
            verify_col, reject_col = st.columns(2)
            with verify_col:
                if st.button("Confirm received", key=f"payment_confirm_{payment_id}"):
                    if not update_fine_payment_decision(
                        payment_id, "confirmed", "Verified by librarian."
                    ):
                        st.error("Could not confirm this payment in MongoDB.")
                        st.stop()
                    st.success("Payment confirmed and applied to the student's outstanding balance.")
                    st.rerun()
            with reject_col:
                if st.button("Reject claim", key=f"payment_reject_{payment_id}"):
                    if not update_fine_payment_decision(
                        payment_id, "rejected", "Not verified by librarian."
                    ):
                        st.error("Could not reject this payment claim in MongoDB.")
                        st.stop()
                    st.warning("Payment claim rejected.")
                    st.rerun()
            st.divider()



    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    st.markdown('<div class="btn-danger2" style="max-width:180px;">', unsafe_allow_html=True)
    if st.button("Sign Out", key="lib_signout", use_container_width=True):
        st.session_state.view="login"; st.session_state.login_role="Student"
        st.session_state.librarian_authenticated=False; st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# ==============================================================================
# FLOATING AGENT BUTTON + FULL-PAGE AGENT VIEW
# ==============================================================================

# --- Floating button CSS (fixed bottom-right) ---
st.markdown("""
<style>
.agent-fab-container{position:fixed;bottom:28px;right:28px;z-index:9999;}
.agent-fab-btn{
  width:68px;height:68px;border-radius:50%;
  background:linear-gradient(135deg,#b5161d,#8a1015);
  border:3px solid #e85b63;color:#fff;font-size:1.7rem;
  cursor:pointer;display:flex;align-items:center;justify-content:center;
  box-shadow:0 6px 24px rgba(181,22,29,.55);transition:transform .2s;
}
.agent-fab-btn:hover{transform:scale(1.08);}
/* Full page agent overlay */
.agent-fullpage{
  position:fixed;top:0;left:0;right:0;bottom:0;z-index:10000;
  background:#111;display:flex;flex-direction:column;
}
.agent-topbar{
  background:#1e1a18;border-bottom:2px solid #b5161d;
  padding:14px 20px;display:flex;align-items:center;gap:12px;
  flex-shrink:0;
}
.agent-topbar-title{font-size:1rem;font-weight:700;color:#f1f5f9;}
.agent-topbar-sub{font-size:.72rem;color:#64748b;}
.agent-body{flex:1;overflow:hidden;display:flex;flex-direction:column;padding:0 16px 12px;}
.agent-messages{flex:1;overflow-y:auto;padding:14px 0;}
.agent-input-row{
  background:#1e1a18;border-top:1px solid #3a3330;
  padding:12px 16px;display:flex;gap:10px;align-items:flex-end;
  flex-shrink:0;
}
.qa-grid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:7px;margin:8px 0 12px;}
.qa-btn{background:#1e1a18;border:1px solid #3a3330;border-radius:8px;
  color:#94a3b8;font-size:.75rem;font-weight:500;padding:8px 10px;
  text-align:left;cursor:pointer;transition:all .15s;}
.qa-btn:hover{background:rgba(181,22,29,.1);border-color:#b5161d;color:#e85b63;}
</style>
""", unsafe_allow_html=True)

# --- Toggle agent view button ---
if st.session_state.view == "student":
    # Floating button using Streamlit native (positioned with CSS hack)
    agent_col_spacer, agent_col_btn = st.columns([20, 1])
    with agent_col_btn:
        fab_label = "✕" if st.session_state.get("show_agent") else "🤖"
        if st.button(fab_label, key="agent_fab_toggle"):
            st.session_state.show_agent = not st.session_state.get("show_agent", False)
            st.rerun()

# --- Full-page Agent Interface ---
if st.session_state.get("show_agent"):
    usn     = st.session_state.get("usn")
    student = st.session_state.get("student")

    if not (st.session_state.view == "student" and student):
        # Not logged in
        st.markdown("""
        <div style="text-align:center;padding:60px 20px;">
          <div style="font-size:3rem;margin-bottom:16px;">📚</div>
          <div style="font-size:1rem;color:#94a3b8;margin-bottom:20px;">
            Please sign in with a student USN to use the Library AI Agent.
          </div>
        </div>""", unsafe_allow_html=True)
        if st.button("Go to Login", key="agent_goto_login"):
            st.session_state.show_agent = False
            st.session_state.view = "login"
            st.session_state.login_role = "Student"
            st.rerun()
    else:
        fine_now = get_student_total_fine(usn)
        fname    = student["name"].split()[0]

        # ── Top bar ────────────────────────────────────────────────
        top_left, top_right = st.columns([5, 1])
        with top_left:
            st.markdown(f"""
            <div class="agent-page-header" style="background:#fff;border-bottom:2px solid #b5161d;
                 padding:12px 18px;display:flex;align-items:center;gap:12px;
                 border-radius:10px 10px 0 0;margin-bottom:4px;">
              <div style="width:40px;height:40px;border-radius:50%;
                   background:linear-gradient(135deg,#b5161d,#8a1015);
                   display:flex;align-items:center;justify-content:center;
                   font-size:1.1rem;flex-shrink:0;">🤖</div>
              <div>
                <div class="agent-page-title" style="font-size:.95rem;font-weight:700;color:#292929;">KLE Library AI Assistant</div>
                <div class="agent-page-meta" style="font-size:.7rem;color:#555;">
                  Chatting as <b style="color:#e85b63;">{fname}</b> ({usn})
                  {f'&nbsp;&middot;&nbsp;<span style="color:#e85b63;">Fine: Rs{fine_now:.2f}</span>' if fine_now > 0 else '&nbsp;&middot;&nbsp;<span style="color:#10b981;">No fines</span>'}
                </div>
              </div>
            </div>""", unsafe_allow_html=True)
        with top_right:
            st.markdown('<div class="btn-ghost">', unsafe_allow_html=True)
            if st.button("✕ Close", key="close_agent_page", use_container_width=True):
                st.session_state.show_agent = False; st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

        # ── Init agent if needed ───────────────────────────────────
        if not st.session_state.agent_ready and not st.session_state.agent_attempted:
            st.markdown(f"""
            <div class="agent-welcome" style="background:#fff;border:1px solid #dedede;border-radius:12px;
                 padding:36px;text-align:center;margin:20px 0;">
              <div style="font-size:2.5rem;margin-bottom:14px;">🤖</div>
              <div class="agent-welcome-title" style="font-size:1rem;font-weight:700;color:#292929;margin-bottom:8px;">
                Hello, {fname}!
              </div>
              <div class="agent-welcome-description" style="font-size:.84rem;color:#555;line-height:1.7;max-width:500px;margin:0 auto 20px;">
                I am your KLE Library AI Assistant. I can help you with:<br>
                📖 Current loans &amp; due dates &nbsp;&middot;&nbsp;
                💰 Fine calculations &nbsp;&middot;&nbsp;
                🎫 Waiver eligibility<br>
                📚 Book recommendations &nbsp;&middot;&nbsp;
                💸 Transaction history &nbsp;&middot;&nbsp;
                🏥 Medical waivers
              </div>
              {f'<div class="agent-welcome-fine" style="background:#fff1f2;border:1px solid #f3b7bc;border-radius:8px;padding:10px 16px;font-size:.82rem;color:#8a1015;margin-bottom:16px;">Outstanding fine: Rs{fine_now:.2f} &nbsp;&middot;&nbsp; Pay via UPI: {UPI_ID}</div>' if fine_now > 0 else ""}
            </div>""", unsafe_allow_html=True)
            if st.button("🚀 Launch AI Assistant", key="start_agent_full", use_container_width=True):
                init_agent(usn, student)

        elif st.session_state.agent_error:
            st.warning(f"Agent error: {st.session_state.agent_error[:150]}")
            st.markdown('<div class="btn-ghost">', unsafe_allow_html=True)
            if st.button("🔄 Retry", key="retry_agent_full"):
                st.session_state.agent_attempted = False
                st.session_state.agent_error = None
                init_agent(usn, student)
            st.markdown("</div>", unsafe_allow_html=True)

        if st.session_state.agent_ready:
            # ── Chat messages (large scrollable area) ─────────────
            chat_html = '<div class="agent-chat-thread" style="background:#fff;border:1px solid #dedede;border-radius:12px;padding:16px;min-height:420px;max-height:520px;overflow-y:auto;">'
            if not st.session_state.messages:
                chat_html += '<div style="text-align:center;padding:60px 20px;color:#555!important;font-size:.85rem;">Start chatting below!</div>'
            else:
                for msg in st.session_state.messages[-20:]:
                    raw = msg.get("content","")
                    if isinstance(raw, list):
                        raw = " ".join((p.get("text","") if isinstance(p,dict) else str(p)) for p in raw)
                    content_html = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', str(raw))
                    content_html = re.sub(r'\*(.*?)\*', r'<i>\1</i>', content_html).replace("\n","<br>")
                    t = msg.get("time","")
                    if msg["role"] == "user":
                        chat_html += f'''<div style="display:flex;justify-content:flex-end;margin:8px 0;">
                          <div>
                            <div class="agent-chat-bubble agent-chat-user" style="background:#b5161d;color:#fff;
                              border-radius:14px 14px 3px 14px;padding:10px 15px;max-width:75%;
                              font-size:.86rem;line-height:1.65;">{content_html}</div>
                            <div class="agent-chat-time" style="font-size:.6rem;color:#666;text-align:right;margin-top:2px;">{t}</div>
                          </div>
                        </div>'''
                    else:
                        chat_html += f'''<div style="display:flex;justify-content:flex-start;align-items:flex-start;margin:8px 0;gap:9px;">
                          <div style="width:32px;height:32px;border-radius:50%;background:linear-gradient(135deg,#b5161d,#8a1015);
                            display:flex;align-items:center;justify-content:center;font-size:.9rem;flex-shrink:0;margin-top:2px;">🤖</div>
                          <div>
                            <div class="agent-chat-bubble" style="background:#fff;color:#242424;border:1px solid #d6d6d6;
                              border-radius:3px 14px 14px 14px;padding:11px 15px;max-width:78%;
                              font-size:.86rem;line-height:1.75;">{content_html}</div>
                            <div class="agent-chat-time" style="font-size:.6rem;color:#666;margin-top:2px;">{t}</div>
                          </div>
                        </div>'''
            chat_html += '</div>'
            st.markdown(chat_html, unsafe_allow_html=True)

            # ── Quick action grid ──────────────────────────────────
            st.markdown('<div style="font-size:.72rem;color:#64748b;font-weight:700;text-transform:uppercase;letter-spacing:1px;margin:12px 0 6px;">Quick Actions</div>', unsafe_allow_html=True)
            qa_cols = st.columns(3)
            quick_actions = [
                ("📖 My Loans",     "What books do I currently have borrowed?"),
                ("💰 My Fines",     "Calculate my outstanding fines. Show breakdown per book."),
                ("🎫 Waiver Check", "Am I eligible for any fine waiver?"),
                ("📚 Recommend",    "Recommend books based on my subjects and interests."),
                ("💸 History",      "Show my borrowing, fine, and UPI payment transaction history."),
                ("🏥 Medical Waiver","I have a medical emergency. How do I get a fine waiver?"),
            ]
            for i, (lbl, prompt) in enumerate(quick_actions):
                with qa_cols[i % 3]:
                    st.markdown('<div class="btn-ghost">', unsafe_allow_html=True)
                    if st.button(lbl, key=f"qa_full_{i}", use_container_width=True):
                        st.session_state.quick_prompt = prompt; st.rerun()
                    st.markdown("</div>", unsafe_allow_html=True)

            # ── Chat input ─────────────────────────────────────────
            quick = st.session_state.pop("quick_prompt", None) if "quick_prompt" in st.session_state else None
            inp_col, send_col, clear_col = st.columns([8, 1, 1])
            with inp_col:
                user_in = st.text_input("Type your message...", value=quick or "",
                    placeholder="Ask about loans, fines, waivers, book recommendations...",
                    label_visibility="collapsed", key="chat_in_full")
            with send_col:
                send = st.button("Send", key="send_full", use_container_width=True)
            with clear_col:
                st.markdown('<div class="btn-ghost">', unsafe_allow_html=True)
                if st.button("Clear", key="clear_chat_full", use_container_width=True):
                    st.session_state.messages = []; st.rerun()
                st.markdown("</div>", unsafe_allow_html=True)

            msg_to_send = (user_in or quick or "").strip()
            if st.session_state.agent_ready and (send or quick) and msg_to_send:
                is_medical_q = any(kw in msg_to_send.lower() for kw in ("medical","hospital","sick","emergency","admitted","icu"))
                if is_medical_q and fine_now > 0 and not st.session_state.get("medical_receipt"):
                    st.session_state.messages.append({"role":"user","content":msg_to_send,"time":tnow()})
                    st.session_state.messages.append({
                        "role":"agent",
                        "content":(
                            f"I understand you have a medical situation. For the **W2 Medical Waiver**:\n\n"
                            f"1. Go to the **Fines & Pay** tab\n"
                            f"2. Click **Upload Medical Receipt** and upload your hospital bill or certificate\n"
                            f"3. Submit the waiver request\n"
                            f"4. The librarian will review and approve — your fine of **Rs{fine_now:.2f}** becomes **Rs0** after approval."
                        ),
                        "time": tnow(),
                    })
                    st.rerun()
                else:
                    st.session_state.messages.append({"role":"user","content":msg_to_send,"time":tnow()})
                    with st.spinner("Thinking..."):
                        try:
                            resp = st.session_state.agent.invoke(msg_to_send)
                        except Exception as e:
                            err = str(e)
                            resp = "Rate limit reached. Wait ~60 seconds and try again." if "429" in err or "EXHAUSTED" in err else f"Error: {err[:200]}"
                    if st.session_state.get("medical_receipt") and any(kw in msg_to_send.lower() for kw in ("waiver","medical","hospital")):
                        receipt = st.session_state.medical_receipt
                        logs = load_json_file(AUDIT_LOG_FILE)
                        for lg in reversed(logs):
                            if lg.get("usn")==usn and lg.get("policy_clause")=="W2" and not lg.get("medical_receipt"):
                                lg["medical_receipt"] = {"filename":receipt["filename"],"size_kb":receipt["size_kb"],
                                    "uploaded_at":receipt["uploaded_at"],"type":receipt["type"],"b64":receipt["b64"]}
                                save_json_file(AUDIT_LOG_FILE, logs); break
                    st.session_state.messages.append({"role":"agent","content":resp,"time":tnow()})
                    st.rerun()