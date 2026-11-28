"""Fix app.py — replace CSS block lines 24-553 with new compact CSS."""
import pathlib

src = pathlib.Path("app.py").read_text(encoding="utf-8")
lines = src.split("\n")

before = "\n".join(lines[:23])    # lines 1-23 (0-indexed 0-22)
after  = "\n".join(lines[553:])   # lines 554+ (0-indexed 553+)

new_css = r"""
# CSS — dark navy + emerald theme
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
*,*::before,*::after{box-sizing:border-box;}
html,body{font-family:'Inter',sans-serif!important;}
.stApp{background-color:#0a0f1e!important;}
#MainMenu,footer,header{visibility:hidden!important;}
::-webkit-scrollbar{width:5px}::-webkit-scrollbar-track{background:#0f172a}::-webkit-scrollbar-thumb{background:#334155;border-radius:4px}
[data-testid="stSidebar"],[data-testid="stSidebarContent"],section[data-testid="stSidebar"]{background-color:#0f172a!important;background:#0f172a!important;border-right:1px solid #1e293b!important;min-width:290px!important;max-width:290px!important;}
[data-testid="stSidebar"]>div,[data-testid="stSidebar"]>div>div,[data-testid="stSidebar"]>div>div>div,section[data-testid="stSidebar"]>div{background-color:#0f172a!important;background:#0f172a!important;}
[data-testid="stSidebarCollapseButton"],[data-testid="stSidebarCollapsedControl"]{display:none!important;}
[data-testid="stSidebar"] p,[data-testid="stSidebar"] span,[data-testid="stSidebar"] div,[data-testid="stSidebar"] label,[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3,[data-testid="stSidebar"] small,[data-testid="stSidebar"] li,[data-testid="stSidebar"] a{color:#cbd5e1!important;}
[data-testid="stSidebar"] hr{border-color:#1e293b!important;margin:8px 0!important;}
[data-testid="stSidebar"] .stButton>button{background:#1e293b!important;color:#94a3b8!important;border:1px solid #334155!important;border-radius:10px!important;font-size:.82rem!important;font-weight:500!important;padding:9px 14px!important;width:100%!important;box-shadow:none!important;text-align:left!important;}
[data-testid="stSidebar"] .stButton>button:hover{background:rgba(16,185,129,.15)!important;color:#10b981!important;border-color:#10b981!important;transform:none!important;box-shadow:none!important;}
.main .block-container{padding:20px 28px!important;max-width:1400px!important;background:transparent!important;}
.main{background-color:#0a0f1e!important;}
.main p,.main span,.main label,.main li,.main h1,.main h2,.main h3,.main h4,[data-testid="stMarkdownContainer"] p,[data-testid="stMarkdownContainer"] span,[data-testid="stMarkdownContainer"] div,[data-testid="stMarkdownContainer"] li,[data-testid="stText"],.stAlert p,.stAlert span{color:#e2e8f0!important;}
.stTextInput>div>div>input{background:#1e293b!important;border:1.5px solid #334155!important;border-radius:12px!important;color:#f1f5f9!important;font-size:.9rem!important;padding:12px 16px!important;}
.stTextInput>div>div>input::placeholder{color:#475569!important;}
.stTextInput>div>div>input:focus{border-color:#10b981!important;box-shadow:0 0 0 3px rgba(16,185,129,.12)!important;outline:none!important;}
.stTextInput>label{color:#94a3b8!important;font-size:.8rem!important;}
.stTextInput>div{background:transparent!important;}
.stButton>button{background:linear-gradient(135deg,#10b981,#059669)!important;color:#fff!important;border:none!important;border-radius:10px!important;font-weight:600!important;font-size:.85rem!important;padding:10px 22px!important;box-shadow:0 2px 10px rgba(16,185,129,.2)!important;transition:all .2s ease!important;}
.stButton>button:hover{transform:translateY(-1px)!important;box-shadow:0 6px 20px rgba(16,185,129,.35)!important;}
.btn-danger .stButton>button{background:linear-gradient(135deg,#ef4444,#dc2626)!important;box-shadow:0 2px 10px rgba(239,68,68,.2)!important;}
.btn-danger .stButton>button:hover{box-shadow:0 6px 20px rgba(239,68,68,.35)!important;}
.qa-btn .stButton>button{background:#1e293b!important;color:#94a3b8!important;border:1px solid #334155!important;box-shadow:none!important;font-size:.79rem!important;font-weight:500!important;text-align:left!important;padding:9px 12px!important;}
.qa-btn .stButton>button:hover{background:rgba(16,185,129,.1)!important;border-color:rgba(16,185,129,.5)!important;color:#10b981!important;transform:none!important;box-shadow:none!important;}
.stTabs [data-baseweb="tab-list"]{background:#0f172a!important;border:1px solid #1e293b!important;border-radius:12px!important;padding:4px!important;gap:3px!important;}
.stTabs [data-baseweb="tab"]{background:transparent!important;border-radius:9px!important;color:#64748b!important;font-weight:500!important;font-size:.85rem!important;padding:9px 18px!important;border:none!important;}
.stTabs [aria-selected="true"]{background:#10b981!important;color:#fff!important;box-shadow:0 2px 8px rgba(16,185,129,.3)!important;}
.stTabs [data-baseweb="tab-panel"]{padding-top:20px!important;background:transparent!important;}
[data-testid="metric-container"]{background:#0f172a!important;border:1px solid #1e293b!important;border-radius:14px!important;padding:16px 20px!important;}
[data-testid="stMetricLabel"],[data-testid="stMetricLabel"] p{color:#64748b!important;}
[data-testid="stMetricValue"],[data-testid="stMetricValue"] div{color:#f8fafc!important;font-weight:800!important;}
[data-testid="stDataFrame"]{border:1px solid #1e293b!important;border-radius:12px!important;}
[data-testid="stExpander"]{background:#0f172a!important;border:1px solid #1e293b!important;border-radius:12px!important;margin-bottom:8px!important;}
[data-testid="stExpander"] summary{color:#cbd5e1!important;font-weight:600!important;}
[data-testid="stExpander"]>div>div{background:#0f172a!important;color:#94a3b8!important;}
.stSuccess{background:rgba(16,185,129,.08)!important;border:1px solid rgba(16,185,129,.25)!important;border-radius:10px!important;}
.stError{background:rgba(239,68,68,.08)!important;border:1px solid rgba(239,68,68,.25)!important;border-radius:10px!important;}
.stWarning{background:rgba(245,158,11,.08)!important;border:1px solid rgba(245,158,11,.25)!important;border-radius:10px!important;}
.stInfo{background:rgba(99,102,241,.08)!important;border:1px solid rgba(99,102,241,.25)!important;border-radius:10px!important;}
.stSuccess p,.stSuccess span{color:#6ee7b7!important;}
.stError p,.stError span{color:#fca5a5!important;}
.stWarning p,.stWarning span{color:#fcd34d!important;}
.stInfo p,.stInfo span{color:#a5b4fc!important;}
.hero-banner{background:linear-gradient(135deg,#0f172a 0%,#1a1040 50%,#0f2d1f 100%);border:1px solid #1e293b;border-radius:20px;padding:28px 32px;margin-bottom:22px;position:relative;overflow:hidden;}
.hero-banner::before{content:'';position:absolute;top:-80px;right:-80px;width:280px;height:280px;background:radial-gradient(circle,rgba(16,185,129,.18) 0%,transparent 70%);border-radius:50%;pointer-events:none;}
.hero-banner::after{content:'';position:absolute;bottom:-50px;left:35%;width:200px;height:200px;background:radial-gradient(circle,rgba(99,102,241,.12) 0%,transparent 70%);border-radius:50%;pointer-events:none;}
.hero-greeting{font-size:1.7rem;font-weight:800;color:#f8fafc!important;line-height:1.3;position:relative;z-index:1;}
.hero-greeting em{color:#10b981!important;font-style:normal;}
.hero-sub{font-size:.87rem;color:#64748b!important;margin-top:5px;position:relative;z-index:1;}
.hero-usn{display:inline-block;margin-top:10px;background:rgba(16,185,129,.1);border:1px solid rgba(16,185,129,.3);color:#34d399!important;font-family:monospace;font-size:.78rem;padding:4px 14px;border-radius:20px;font-weight:600;letter-spacing:1.5px;position:relative;z-index:1;}
.metric-card{background:#0f172a;border:1px solid #1e293b;border-radius:16px;padding:20px 22px;position:relative;overflow:hidden;transition:transform .2s,box-shadow .2s;}
.metric-card:hover{transform:translateY(-2px);box-shadow:0 8px 32px rgba(0,0,0,.4);}
.metric-card::before{content:'';position:absolute;top:0;left:0;right:0;height:2px;border-radius:16px 16px 0 0;}
.metric-card.green{border-color:rgba(16,185,129,.25);}.metric-card.green::before{background:linear-gradient(90deg,#10b981 0%,transparent 80%);}
.metric-card.amber{border-color:rgba(245,158,11,.25);}.metric-card.amber::before{background:linear-gradient(90deg,#f59e0b 0%,transparent 80%);}
.metric-card.red{border-color:rgba(239,68,68,.25);}.metric-card.red::before{background:linear-gradient(90deg,#ef4444 0%,transparent 80%);}
.metric-card.purple{border-color:rgba(139,92,246,.25);}.metric-card.purple::before{background:linear-gradient(90deg,#8b5cf6 0%,transparent 80%);}
.metric-icon{font-size:1.5rem;margin-bottom:10px;display:block;}
.metric-value{font-size:2rem;font-weight:900;color:#f8fafc!important;line-height:1;margin-bottom:5px;}
.metric-label{font-size:.73rem;color:#64748b!important;font-weight:600;text-transform:uppercase;letter-spacing:.8px;}
.metric-sub{font-size:.71rem;color:#475569!important;margin-top:5px;}
.section-title{font-size:.88rem;font-weight:700;color:#94a3b8!important;margin-bottom:12px;text-transform:uppercase;letter-spacing:.8px;display:flex;align-items:center;gap:8px;}
.section-title::after{content:'';flex:1;height:1px;background:#1e293b;}
.info-card{background:#0f172a;border:1px solid #1e293b;border-radius:14px;padding:18px 20px;margin-bottom:12px;transition:border-color .2s;}
.info-card:hover{border-color:#334155;}
.card-row{display:flex;justify-content:space-between;align-items:center;padding:7px 0;border-bottom:1px solid #1a2333;font-size:.82rem;}
.card-row:last-child{border-bottom:none;}
.card-label{color:#64748b!important;font-weight:500;}
.card-value{color:#e2e8f0!important;font-weight:600;text-align:right;max-width:60%;}
.book-card{background:#0f172a;border:1px solid #1e293b;border-left:3px solid #334155;border-radius:12px;padding:14px 16px;margin-bottom:10px;transition:all .2s;}
.book-card.overdue{border-left-color:#ef4444;background:rgba(239,68,68,.03);}
.book-card.active{border-left-color:#10b981;}
.book-card:hover{background:#111827;border-color:#334155;}
.book-title{font-weight:600;font-size:.9rem;color:#f1f5f9!important;margin-bottom:3px;}
.book-author{font-size:.77rem;color:#64748b!important;}
.book-meta{font-size:.75rem;color:#475569!important;margin-top:8px;}
.chat-container{background:#0a0f1e;border:1px solid #1e293b;border-radius:16px;padding:18px;min-height:420px;max-height:520px;overflow-y:auto;}
.chat-msg-user{display:flex;justify-content:flex-end;margin:10px 0;}
.chat-msg-agent{display:flex;justify-content:flex-start;align-items:flex-start;margin:10px 0;gap:10px;}
.bubble-user{background:linear-gradient(135deg,#10b981,#059669);color:#fff!important;border-radius:18px 18px 4px 18px;padding:11px 16px;max-width:74%;font-size:.87rem;line-height:1.65;box-shadow:0 3px 14px rgba(16,185,129,.22);}
.bubble-agent{background:#1e293b;color:#e2e8f0!important;border:1px solid #334155;border-radius:4px 18px 18px 18px;padding:13px 16px;max-width:74%;font-size:.87rem;line-height:1.8;}
.bubble-agent b,.bubble-agent strong{color:#34d399!important;}
.bubble-agent code{background:rgba(16,185,129,.1);color:#34d399!important;padding:1px 6px;border-radius:4px;font-size:.82rem;}
.agent-icon{width:32px;height:32px;border-radius:50%;background:linear-gradient(135deg,#10b981,#059669);display:flex;align-items:center;justify-content:center;font-size:.95rem;flex-shrink:0;margin-top:3px;}
.chat-time{font-size:.66rem;color:#475569!important;margin-top:4px;}
.feature-card{background:#0f172a;border:1px solid #1e293b;border-radius:16px;padding:24px 20px;text-align:center;transition:all .25s;height:100%;}
.feature-card:hover{border-color:rgba(16,185,129,.5);transform:translateY(-3px);box-shadow:0 10px 32px rgba(16,185,129,.1);}
.feature-icon{font-size:2rem;margin-bottom:12px;}
.feature-title{font-size:.95rem;font-weight:700;color:#10b981!important;margin-bottom:8px;}
.feature-desc{font-size:.8rem;color:#64748b!important;line-height:1.65;}
.badge{display:inline-block;padding:3px 10px;border-radius:20px;font-size:.72rem;font-weight:600;}
.badge-green{background:rgba(16,185,129,.12);color:#10b981!important;border:1px solid rgba(16,185,129,.25);}
.badge-amber{background:rgba(245,158,11,.12);color:#f59e0b!important;border:1px solid rgba(245,158,11,.25);}
.badge-red{background:rgba(239,68,68,.12);color:#ef4444!important;border:1px solid rgba(239,68,68,.25);}
.badge-blue{background:rgba(99,102,241,.12);color:#818cf8!important;border:1px solid rgba(99,102,241,.25);}
.badge-purple{background:rgba(139,92,246,.12);color:#a78bfa!important;border:1px solid rgba(139,92,246,.25);}
.tag-pill{display:inline-block;background:rgba(99,102,241,.1);border:1px solid rgba(99,102,241,.2);color:#818cf8!important;border-radius:20px;padding:3px 12px;font-size:.73rem;font-weight:500;margin:2px;}
.sb-avatar{width:50px;height:50px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:1.2rem;font-weight:800;color:#fff!important;flex-shrink:0;}
.login-card{background:#0f172a;border:1px solid #1e293b;border-radius:22px;padding:40px 44px;box-shadow:0 24px 80px rgba(0,0,0,.6);position:relative;overflow:hidden;}
.login-card::before{content:'';position:absolute;top:-80px;right:-80px;width:240px;height:240px;background:radial-gradient(circle,rgba(16,185,129,.1) 0%,transparent 70%);border-radius:50%;pointer-events:none;}
.waiver-card{background:#0f172a;border:1px solid #1e293b;border-left:4px solid #f59e0b;border-radius:14px;padding:20px 22px;margin-bottom:16px;}
</style>
""", unsafe_allow_html=True)"""

pathlib.Path("app.py").write_text(before + new_css + "\n\n" + after, encoding="utf-8")
print("Done. Lines:", pathlib.Path("app.py").read_text(encoding="utf-8").count("\n"))
