import json
import re
from collections import Counter
from urllib.parse import urlparse

import pandas as pd
import streamlit as st

from components.ui import header
from database import db

st.set_page_config(page_title="ORACLE dashboard", page_icon="📊", layout="wide")
header()
st.header("Research dashboard")


@st.fragment(run_every="10s")
def dashboard():
    rows = db.run("SELECT day, question, data FROM runs ORDER BY id DESC")
    if not rows:
        st.info("No data yet. Run an investigation and it will appear here.")
        return

    search = st.text_input("Filter by question", placeholder="Type a keyword")
    cases = [(day, q, json.loads(data)) for day, q, data in rows
             if search.lower() in q.lower()]
    if not cases:
        st.warning("No investigations match that keyword.")
        return

    sources = [s for _, _, d in cases for s in d["sources"]]
    domains = Counter(urlparse(s["url"]).netloc.removeprefix("www.") for s in sources)
    a, b, c = st.columns(3)
    a.metric("Investigations", len(cases), border=True)
    b.metric("Sources collected", len(sources), border=True)
    c.metric("Unique websites", len(domains), border=True)

    left, right = st.columns(2)
    with left:
        st.subheader("Investigations per day")
        st.bar_chart(pd.Series(Counter(day for day, _, _ in cases)).sort_index(),
                     color="#E3B341")
    with right:
        st.subheader("Most used websites")
        st.bar_chart(pd.Series(dict(domains.most_common(8))), color="#5FD3C6",
                     horizontal=True)

    st.subheader("Fact-check labels")
    labels = Counter(
        m.lower().capitalize()
        for _, _, d in cases
        for m in re.findall(r"\b(partly supported|unsupported|supported)\b", d["audit"], re.I))
    if labels:
        st.bar_chart(pd.Series(labels), color="#E3B341")
    st.caption("Approximate: counts label words in the AI’s audit text.")

    st.subheader("Recent investigations")
    st.dataframe(pd.DataFrame(
        [{"Date": day, "Question": q, "Sources": len(d["sources"])} for day, q, d in cases]),
        hide_index=True, use_container_width=True)


dashboard()
