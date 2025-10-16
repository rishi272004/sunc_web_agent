import os
from flask import Flask, render_template, request
from dotenv import load_dotenv
from serper_search_agent_sync import SerperSearchAgent

# Load environment variables from .env
load_dotenv()

app = Flask(__name__)

# Get API key from env
API_KEY = os.getenv("SERPER_API_KEY")
agent = SerperSearchAgent(api_key=API_KEY)

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    summary = None
    query = None

    if request.method == "POST":
        query = request.form.get("query")
        if query:
            res = agent.search(query, num=5)
            organic = res.get("organic", [])
            results = [
                {
                    "title": r.get("title"),
                    "link": r.get("link") or r.get("url"),
                    "snippet": r.get("snippet"),
                }
                for r in organic
            ]
            summary = agent.summarize_snippets(res)

    return render_template("index.html", query=query, results=results, summary=summary)


if __name__ == "__main__":
    app.run(debug=True)
