import json
import streamlit as st
import config
from components.pdf import make_pdf
from components.ui import header, trail, source_graph
from database import db
from engine.workflow import STAGES, build_graph

st.set_page_config(page_title="ORACLE", page_icon="🔎", layout="wide")
header()

used = db.used_today()
with st.sidebar:
    st.subheader("Today’s usage")
    st.progress(min(used / max(config.DAILY_LIMIT, 1), 1.0),
                text=f"{used} of {config.DAILY_LIMIT} investigations")
    st.subheader("Case history")
    for run_id, question, data in db.history():
        if st.button(question[:45], key=f"run{run_id}", use_container_width=True):
            st.session_state.result = json.loads(data)

with st.form("ask"):
    question = st.text_area("What should ORACLE investigate?",
                            placeholder="e.g. How will post-quantum cryptography affect online banking?")
    start = st.form_submit_button("Start investigation", type="primary")

slot = st.empty()
if start:
    if not question.strip():
        st.warning("Enter a question to investigate.")
    elif not (config.GEMINI_API_KEY and config.TAVILY_API_KEY):
        st.error("API keys are missing. Add them to .env and restart the app.")
    elif used >= config.DAILY_LIMIT:
        st.error("Daily limit reached. Try again tomorrow or change it in .env.")
    else:
        st.session_state.pop("result", None)
        result = {"question": question.strip()}
        trail(slot, STAGES, 0)
        try:
            with st.spinner("Agents are working…"):
                done = 0
                for update in build_graph().stream(dict(result), stream_mode="updates"):
                    for output in update.values():
                        result.update(output)
                    done += 1
                    trail(slot, STAGES, done)
            db.save(result)
            st.session_state.result = result
            st.rerun()
        except Exception as error:
            st.error(f"Investigation stopped: {error}")

result = st.session_state.get("result")
if result:
    trail(slot, STAGES, len(STAGES))
    st.header(result["question"])
    tabs = st.tabs(["Brief", "Fact check", "Contradictions", "Sources", "Evidence map"])
    with tabs[0]:
        st.markdown(result["report"])
        st.download_button("Download PDF", make_pdf(result), "oracle_brief.pdf",
                           "application/pdf", type="primary")
    with tabs[1]:
        st.markdown(result["audit"])
    with tabs[2]:
        st.markdown(result["conflicts"])
    with tabs[3]:
        for s in result["sources"]:
            with st.expander(f"{s['id']}  {s['title']}"):
                st.write(s["content"])
                st.link_button("Open source", s["url"])
    with tabs[4]:
        source_graph(result)
    st.caption("AI verification can be wrong. Check the original sources.")
elif not start:
    trail(slot, STAGES, -1)
