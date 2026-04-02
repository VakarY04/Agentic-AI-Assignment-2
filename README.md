# 🔬 Autonomous Research Agent
### Assignment 2 — LangChain AI Agent

> An AI-powered agent that automatically researches any topic using the web and Wikipedia, then generates a structured professional report.

---

## 🏗 Architecture

```
User Input (Topic)
       │
       ▼
┌─────────────────────────────────┐
│     ReAct Agent (LangChain)     │
│  ┌───────────┐  ┌────────────┐  │
│  │ WebSearch │  │ Wikipedia  │  │
│  │(DuckDuckGo│  │  Tool      │  │
│  └───────────┘  └────────────┘  │
│         LLM: Groq LLaMA 3       │
└─────────────────────────────────┘
       │
       ▼
 Raw Research Findings
       │
       ▼
┌─────────────────┐
│  Report Writer  │  ← Groq LLM
└─────────────────┘
       │
       ▼
 Structured Report (.md)
```

---

## 📦 Project Structure

```
research_agent/
├── agent.py          # Core ReAct agent + report generator
├── app.py            # Streamlit web UI
├── requirements.txt  # Python dependencies
├── .env.example      # Environment variable template
└── README.md         # This file
```

---

## 🚀 Quick Start

### Step 1 — Clone & Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2 — Configure API Key

```bash
# Copy the template
cp .env.example .env

# Edit .env and add your key
# Get free key at: https://console.groq.com
GROQ_API_KEY=gsk_your_key_here
```

### Step 3 — Run (choose one)

**Option A — Command Line:**
```bash
python agent.py
# Enter topic when prompted, e.g.: Impact of AI in Healthcare
```

**Option B — Web UI (Streamlit):**
```bash
streamlit run app.py
# Open http://localhost:8501 in your browser
```

---

## 🛠 Tools Used

| Tool | Purpose | Library |
|------|---------|---------|
| 🌐 DuckDuckGo Search | Real-time web search | `langchain-community` |
| 📚 Wikipedia | Background knowledge | `langchain-community` |
| 🤖 Groq LLaMA 3 70B | LLM reasoning & writing | `langchain-groq` |
| 🔗 ReAct Agent | Tool orchestration | `langchain` |

---

## 📄 Report Structure

Every generated report includes:

1. **Cover Page** — Title, date, agent info
2. **Introduction** — Topic overview & significance
3. **Key Findings** — Core research insights
4. **Challenges** — Limitations & obstacles
5. **Future Scope** — Trends & opportunities
6. **Conclusion** — Summary & outlook

---

## 💡 Example Topics

- `Impact of AI in Healthcare`
- `Quantum Computing Applications`
- `Climate Change and Renewable Energy`
- `Blockchain in Supply Chain`
- `Large Language Models`

---

## ⚙️ How It Works

1. **Input**: User provides a research topic
2. **ReAct Loop**: Agent thinks → searches → observes (repeats 4-8 times)
   - Uses DuckDuckGo for current web data
   - Uses Wikipedia for established knowledge
3. **Synthesis**: LLM compiles raw findings into structured report
4. **Output**: Markdown report saved to file

---

## 🔑 Get Free Groq API Key

1. Go to [console.groq.com](https://console.groq.com)
2. Sign up (free)
3. Create API key
4. Add to `.env` file

*Groq offers free tier with generous rate limits — perfect for this assignment!*
