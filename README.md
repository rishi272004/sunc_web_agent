# 🔍 Sync Web Search Agent

A simple **Flask app** that uses the **Serper API** to perform real-time Google-style searches and summarize results.

## 🚀 Setup

git clone https://github.com/rishi272004/sunc_web_agent.git
cd sunc_web_agent
python -m venv venv
venv\Scripts\activate     # (Windows)
# source venv/bin/activate  (Mac/Linux)
pip install flask python-dotenv requests
Create a .env file:

bash
Copy code
SERPER_API_KEY=your_serper_api_key_here
Run the app:

bash
Copy code
python app.py
Visit → http://127.0.0.1:5000

📁 Files
app.py → Flask app

serper_search_agent_sync.py → Search logic

templates/index.html → UI template

.env → API key (ignored in Git)

⚡ Notes
.env and __pycache__/ are ignored via .gitignore

Cached search results for faster performance

Uses python-dotenv for secure key loading
