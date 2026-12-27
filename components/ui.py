import re
import streamlit as st

CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Spectral:wght@500;700&family=IBM+Plex+Sans:wght@400;500;600&display=swap');
html, body, .stApp, .stMarkdown, button, textarea {font-family:'IBM Plex Sans',sans-serif}
.stApp {background:radial-gradient(900px 420px at 85% -10%,#1d3557 0%,#0E1A2B 65%)}
.block-container {max-width:1080px;padding-top:3.5rem}
h1,h2,h3,.brand {font-family:'Spectral',serif !important}
.brand {font-size:clamp(2.8rem,8vw,5rem);font-weight:700;line-height:1;letter-spacing:.04em}
.tag {color:#A9BAD3;font-size:1.15rem;margin:.6rem 0 1.8rem}
section[data-testid="stSidebar"] {border-right:1px solid #2A3D5C}
textarea {font-size:1.05rem !important}
.stButton button,.stDownloadButton button {border-radius:6px;font-weight:600;padding:.6rem 1.4rem}
.trail {display:grid;grid-template-columns:repeat(5,1fr);margin:1.5rem 0}
.node {border-top:3px solid #2A3D5C;padding-top:.7rem;color:#7F93B2;font-size:.9rem}
.node b {display:block;font-family:'Spectral',serif;font-size:1.4rem}
.node.done {border-color:#E3B341;color:#E8EEF7}
.node.live {border-color:#5FD3C6;color:#5FD3C6}
.stTabs [data-baseweb="tab"] {font-weight:600}
@media(max-width:640px){.trail{grid-template-columns:1fr;gap:.6rem}}
</style>"""


def header():
    st.markdown(CSS, unsafe_allow_html=True)
    st.markdown('<div class="brand">ORACLE</div><div class="tag">Beyond answers. Into intelligence.</div>',
                unsafe_allow_html=True)


def trail(slot, stages, done):
    html = ""
    for i, (_, label, _) in enumerate(stages):
        cls = "done" if i < done else "live" if i == done else ""
        html += f'<div class="node {cls}"><b>{i + 1}</b>{label}</div>'
    slot.markdown(f'<div class="trail">{html}</div>', unsafe_allow_html=True)


def source_graph(result):
    lines = ['digraph{rankdir=LR;bgcolor="transparent";node[shape=box,style="rounded,filled",'
             'fillcolor="#16263D",color="#E3B341",fontcolor="#E8EEF7"];edge[color="#7F93B2"];']
    known = {s["id"] for s in result["sources"]}
    findings = [l for l in result["findings"].splitlines() if re.search(r"\[S\d", l)]
    for n, line in enumerate(findings, 1):
        for group in re.findall(r"\[(S\d+(?:\s*,\s*S\d+)*)\]", line):
            for sid in re.findall(r"S\d+", group):
                if sid in known:
                    lines.append(f'"{sid}" -> "Finding {n}";')
    st.graphviz_chart("".join(lines) + "}")
