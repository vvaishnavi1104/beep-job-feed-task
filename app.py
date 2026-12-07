"""Run: pip install flask && python app.py   ->   GET /jobs?city=Pune&q=analyst"""
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()

@app.get("/jobs")
def jobs():
    fresher_only = request.args.get("fresher_only", "true").lower() not in ("false", "0", "no")
    results = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"), fresher_only=fresher_only)
    return jsonify(results)

@app.get("/")
def home():
    return {"endpoints": ["/jobs?city=Pune&q=analyst"]}

if __name__ == "__main__":
    app.run(port=5000)
