from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

# AI-inspired threat detection:
# This beginner-friendly engine uses weighted security indicators.
# It is a demonstration, not a trained machine-learning model.

THREAT_PATTERNS = [
    ("SQL Injection", re.compile(r"(\bunion\s+select\b|'\s*or\s+'?1'?\s*=\s*'?1|--|;\s*drop\s+table)", re.I), 35),
    ("Cross-Site Scripting (XSS)", re.compile(r"(<\s*script\b|javascript\s*:|onerror\s*=|onload\s*=)", re.I), 30),
    ("Command Injection", re.compile(r"(;\s*(cat|curl|wget|rm|whoami)\b|\|\s*(bash|sh)\b)", re.I), 35),
    ("Path Traversal", re.compile(r"(\.\./|\.\.\\|%2e%2e)", re.I), 25),
    ("Phishing Indicator", re.compile(r"(verify your account|urgent password|claim your prize|login immediately)", re.I), 20),
]

def analyze_activity(activity, url, failed_attempts):
    combined_text = f"{activity} {url}".strip()
    findings = []
    score = 0

    for name, pattern, weight in THREAT_PATTERNS:
        if pattern.search(combined_text):
            findings.append({
                "threat": name,
                "severity": "High" if weight >= 30 else "Medium",
                "reason": f"Matched a known suspicious pattern (+{weight} points)"
            })
            score += weight

    if failed_attempts >= 5:
        points = min(30, (failed_attempts - 4) * 6)
        findings.append({
            "threat": "Possible Brute-Force Attack",
            "severity": "High" if failed_attempts >= 8 else "Medium",
            "reason": f"{failed_attempts} failed login attempts detected (+{points} points)"
        })
        score += points

    score = min(score, 100)

    if score >= 60:
        status = "High Risk"
        recommendation = "Block the suspicious request, review security logs, and reset affected credentials if needed."
    elif score >= 25:
        status = "Medium Risk"
        recommendation = "Investigate this activity and validate the source before allowing it."
    else:
        status = "Low Risk"
        recommendation = "No strong threat indicator was found. Continue monitoring and keep software updated."

    if not findings:
        findings.append({
            "threat": "No known threat pattern detected",
            "severity": "Info",
            "reason": "The submitted activity did not match the demo detection rules."
        })

    return {
        "status": status,
        "risk_score": score,
        "findings": findings,
        "recommendation": recommendation,
        "disclaimer": "Demo analysis only. This tool does not replace a professional security scanner."
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/health")
def health():
    return jsonify({"status": "online", "message": "System Security API is running"})

@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    activity = str(data.get("activity", ""))[:3000]
    url = str(data.get("url", ""))[:1000]

    try:
        failed_attempts = int(data.get("failed_attempts", 0))
    except (TypeError, ValueError):
        return jsonify({"error": "Failed login attempts must be a whole number."}), 400

    if failed_attempts < 0 or failed_attempts > 100000:
        return jsonify({"error": "Failed login attempts must be between 0 and 100000."}), 400

    if not activity.strip() and not url.strip() and failed_attempts == 0:
        return jsonify({"error": "Enter activity text, a URL, or failed login attempts to analyze."}), 400

    return jsonify(analyze_activity(activity, url, failed_attempts))

if __name__ == "__main__":
    app.run(debug=True)
