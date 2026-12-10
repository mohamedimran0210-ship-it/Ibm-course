const form = document.getElementById("scanForm");
const resultBox = document.getElementById("result");

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const button = document.getElementById("scanButton");
  button.disabled = true;
  button.textContent = "Analyzing...";

  const payload = {
    activity: document.getElementById("activity").value,
    url: document.getElementById("url").value,
    failed_attempts: document.getElementById("attempts").value
  };

  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    const data = await response.json();

    if (!response.ok) throw new Error(data.error || "Analysis failed");
    showResult(data);
  } catch (error) {
    alert(error.message + ". Make sure the Python server is running.");
  } finally {
    button.disabled = false;
    button.innerHTML = "<span>⌕</span> Analyze Security";
  }
});

function showResult(data) {
  resultBox.classList.remove("hidden");
  document.getElementById("score").textContent = data.risk_score;
  document.getElementById("status").textContent = data.status;
  document.getElementById("status").className = "status " +
    (data.status === "High Risk" ? "high" : data.status === "Medium Risk" ? "medium" : "");
  document.getElementById("meterFill").style.width = data.risk_score + "%";
  document.getElementById("meterFill").style.background =
    data.risk_score >= 60 ? "#ff6878" : data.risk_score >= 25 ? "#ffc45e" : "#47d7b0";

  const findings = document.getElementById("findings");
  findings.innerHTML = "";
  data.findings.forEach(item => {
    const card = document.createElement("div");
    card.className = "finding";
    const title = document.createElement("strong");
    title.textContent = item.threat + " · " + item.severity;
    const reason = document.createElement("p");
    reason.textContent = item.reason;
    card.append(title, reason);
    findings.appendChild(card);
  });

  document.getElementById("recommendation").textContent = data.recommendation;
  document.getElementById("disclaimer").textContent = data.disclaimer;
  resultBox.scrollIntoView({behavior: "smooth", block: "start"});
}

document.querySelectorAll(".sample").forEach(button => {
  button.addEventListener("click", () => {
    const kind = button.dataset.kind;
    document.getElementById("activity").value = "";
    document.getElementById("url").value = "";
    document.getElementById("attempts").value = "0";

    if (kind === "safe") {
      document.getElementById("activity").value = "Normal user login from the company portal.";
    } else if (kind === "sql") {
      document.getElementById("activity").value = "Login input: ' OR '1'='1";
    } else if (kind === "xss") {
      document.getElementById("activity").value = '<script>alert("test")</script>';
    } else if (kind === "brute") {
      document.getElementById("activity").value = "Repeated login failures for one account.";
      document.getElementById("attempts").value = "8";
    }
    form.requestSubmit();
  });
});
