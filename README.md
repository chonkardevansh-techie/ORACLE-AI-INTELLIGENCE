[ReadMe.md](https://github.com/user-attachments/files/36896564/ReadMe.md)
<div align="center">

# 🔎 ORACLE: AI Intelligence Investigator

### Beyond Answers. Into Intelligence.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-app-FF4B4B?logo=streamlit&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-5%20stages-1C3C3C)
![Gemini](https://img.shields.io/badge/Gemini-AI-8E75B2)
![Tavily](https://img.shields.io/badge/Tavily-search-0E1A2B)

**[🚀 Open the live app](https://YOUR-APP-NAME.streamlit.app)**

</div>

ORACLE is a research application that turns one question into a source-cited intelligence brief. It searches the web, analyses what it finds, checks the claims and looks for disagreement.

## ✨ Features

- Five specialised stages orchestrated with LangGraph
- Tavily web search with URL deduplication and numbered sources
- Fact check and contradiction review
- Evidence map linking findings to cited sources
- Live dashboard with charts and a keyword filter
- PDF download and per-session history
- Daily investigation limit

## 🧠 How it works

```mermaid
flowchart LR
    Q([Question]) --> R[Research] --> A[Analysis] --> F[Fact check] --> C[Contradictions] --> B[Report]
    B --> O([Brief and PDF])
```

## ⚙️ Run it locally (Windows)

You need Python 3.12, Git, a [Gemini API key](https://aistudio.google.com/apikey) and a [Tavily API key](https://app.tavily.com/).

```powershell
git clone https://github.com/chonkardevansh-techie/ORACLE-AI-INTELLIGENCE.git
cd ORACLE-AI-INTELLIGENCE
py -3.12 -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
notepad .env
```

Paste this into `.env`, add your keys and save:

```env
GEMINI_API_KEY=your_google_ai_studio_key
TAVILY_API_KEY=your_tavily_key
GEMINI_MODEL=gemini-3.5-flash-lite
DAILY_INVESTIGATION_LIMIT=3
MAX_SEARCH_RESULTS=6
```

Then start the app:

```powershell
python -m streamlit run app.py
```

Open http://localhost:8501.

<details>
<summary><b>☁️ Deploy on Streamlit Community Cloud</b></summary>

1. Push the code to GitHub.
2. Create an app on [share.streamlit.io](https://share.streamlit.io) with `app.py` as the main file and Python 3.12.
3. Add the settings above under **Secrets**, as `NAME = "value"`.
4. Deploy, then choose who can view the app.

</details>

<details>
<summary><b>🛠️ Troubleshooting</b></summary>

| Problem | Fix |
|---|---|
| `No module named 'components'` | Keep the folder structure below |
| `streamlit` is not recognised | Activate `venv`, then use `python -m streamlit run app.py` |
| API keys are missing | Check the file is named `.env`, then restart |
| Daily limit reached | Raise `DAILY_INVESTIGATION_LIMIT` |

</details>

<details>
<summary><b>📁 Project structure</b></summary>

```text
├── app.py
├── config.py
├── requirements.txt
├── agents/pipeline.py
├── engine/workflow.py
├── database/db.py
├── components/ (ui.py, pdf.py)
└── pages/1_Dashboard.py
```

</details>

## 🔐 Security

Never commit `.env` or share your API keys. Questions and source text are sent to Gemini and Tavily.

## ⚠️ Limitations

- AI-generated checks can be wrong, so verify the original sources.
- History is tied to the browser session, and hosted data may be lost on restart.
- The daily limit is shared by all visitors and is not a billing cap.

## 👤 Author

Built by [chonkardevansh-techie](https://github.com/chonkardevansh-techie), BSc IT student.
