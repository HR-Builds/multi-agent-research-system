# 🤖 Multi-Agent Research System

An AI-powered **Multi-Agent Research System** built with **Python, LangChain, LangGraph, and Streamlit**. The system uses multiple specialized AI agents that collaborate to research a given topic, analyze information, and generate a structured final research report.

The project demonstrates the use of **Agentic AI, multi-agent workflows, LLM orchestration, and automated research**.

---

## 🚀 Live Demo

🔗 **Streamlit App:**
*Add your deployed Streamlit URL here*

---

## 📌 Features

* 🤖 **Multi-Agent Architecture**
* 🔎 Automated research and information gathering
* 🧠 Specialized AI agents for different research tasks
* 🔄 Agent-to-agent workflow using **LangGraph**
* 📝 Generates structured research reports
* 📊 Streamlit-based user interface
* ⚡ Automated workflow from research query to final report
* 🧩 Modular and extensible architecture
* 🔐 API keys managed through environment variables / Streamlit Secrets

---

## 🏗️ How It Works

The system follows a multi-agent workflow where different agents handle different responsibilities.

```text
                    ┌─────────────────────┐
                    │     User Query      │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Research Agent    │
                    │ Information Search  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Analysis Agent    │
                    │ Analyze Information │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │  Writer / Report    │
                    │      Agent          │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Final Research    │
                    │       Report        │
                    └─────────────────────┘
```

Each agent has a specific role, allowing the system to break a complex research problem into smaller tasks.

---

## 🧠 Multi-Agent Workflow

### 1. User Query

The user enters a research topic through the Streamlit interface.

Example:

```text
Research the impact of Artificial Intelligence on healthcare.
```

### 2. Research Agent 🔎

The research agent gathers relevant information related to the user's query.

Its responsibility is to:

* Understand the research topic
* Search for relevant information
* Collect useful findings
* Provide research material to the next agent

### 3. Analysis Agent 🧠

The analysis agent processes the collected information.

It:

* Identifies important points
* Extracts key findings
* Organizes information
* Removes unnecessary information
* Produces useful insights

### 4. Report Agent 📝

The final agent converts the research and analysis into a structured report.

The report can include:

* Introduction
* Key findings
* Analysis
* Important insights
* Conclusion

### 5. Final Output 📄

The completed research report is displayed through the Streamlit interface.

---

## 🛠️ Tech Stack

| Technology                         | Purpose                      |
| ---------------------------------- | ---------------------------- |
| 🐍 Python                          | Core programming language    |
| 🦜 LangChain                       | LLM application framework    |
| 🔗 LangGraph                       | Agent workflow orchestration |
| 🤖 LLM                             | AI reasoning and generation  |
| 🎈 Streamlit                       | Web interface                |
| 🔐 Environment Variables / Secrets | API key management           |
| 🔎 Search / Research Tools         | Information gathering        |

---

## 📂 Project Structure

```text
multi-agent-research-system/
│
├── app.py
├── agents/
│   ├── research_agent.py
│   ├── analysis_agent.py
│   └── report_agent.py
│
├── workflow/
│   └── graph.py
│
├── requirements.txt
├── .gitignore
├── README.md
└── ...
```

> The exact structure may vary depending on the implementation.

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/HR-Builds/multi-agent-research-system.git
```

### 2. Navigate to the Project

```bash
cd multi-agent-research-system
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key_here
```

If your project uses other APIs, add them to the `.env` file as required.

### ⚠️ Important

Never upload your `.env` file or API keys to GitHub.

Make sure `.gitignore` contains:

```gitignore
.env
venv/
__pycache__/
*.pyc
.streamlit/secrets.toml
```

For Streamlit deployment, API keys should be stored using **Streamlit Secrets** rather than hard-coding them into the application.

---

## ▶️ Run the Application

Start the Streamlit application with:

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 💡 Example Research Queries

You can use queries such as:

```text
What are the latest trends in Artificial Intelligence?
```

```text
Research the impact of AI on software development.
```

```text
Compare traditional machine learning with generative AI.
```

```text
What are the advantages and limitations of multi-agent AI systems?
```

---

## 🎯 Project Objectives

This project was developed to demonstrate practical implementation of:

* Agentic AI
* Multi-agent systems
* LLM orchestration
* LangChain
* LangGraph
* Prompt engineering
* AI workflow automation
* Research automation
* Streamlit application development

---

## 🔄 Future Improvements

Some potential improvements include:

* 🌐 Add more web research sources
* 🤝 Add more specialized agents
* 📚 Add document/PDF research capabilities
* 🧠 Add long-term memory
* 💾 Store research history
* 📊 Add research visualizations
* 📄 Export reports to PDF
* 🔍 Improve source verification
* ⚡ Optimize agent execution
* 🧑‍💻 Add user authentication
* ☁️ Deploy with scalable infrastructure

---

## 🔐 Security

API keys are **not stored directly in the source code**.

The project uses environment variables or deployment secrets to keep sensitive credentials secure.

**Never commit credentials such as:**

```text
GROQ_API_KEY
OPENAI_API_KEY
GOOGLE_API_KEY
```

to a public GitHub repository.

---

## 📚 What I Learned

Through this project, I gained practical experience with:

* Building AI agents
* Designing multi-agent workflows
* Using LangGraph for workflow orchestration
* Integrating LLMs with Python
* Creating modular AI applications
* Building Streamlit interfaces
* Managing API credentials securely
* Deploying AI applications
* Understanding Agentic AI architecture

---

## 👨‍💻 Author

**Hassan Rashid**

Currently learning:

* 🐍 Python
* 🦜 LangChain
* 🔎 RAG Systems
* 🤖 AI Chatbot Development
* ⚡ FastAPI
* 🧠 Agentic AI
* 🔗 Multi-Agent Systems

---

## ⭐ Support

If you found this project useful or interesting, consider giving the repository a ⭐ on GitHub.

---

## 📜 License

This project is intended for educational and portfolio purposes.
