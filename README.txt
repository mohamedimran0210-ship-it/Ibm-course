AI-BASED SYSTEM SECURITY PROJECT
================================

1. Install Python 3.10 or newer.
2. Open Command Prompt / Terminal in this project folder.
3. (Optional but recommended) Create a virtual environment:
   python -m venv venv
   Windows: venv\Scripts\activate
   macOS/Linux: source venv/bin/activate
4. Install the dependency:
   pip install -r requirements.txt
5. Run the application:
   python backend.py
6. Open this address in your browser:
   http://127.0.0.1:5000

FILES
-----
backend.py          Flask backend and threat analysis
templates/index.html Frontend page
static/style.css    Page design
static/script.js    Frontend interaction and API request
requirements.txt    Python dependency list

HOW IT WORKS
------------
The browser sends activity text, a URL, and failed-login count to
/api/analyze. Python checks for common suspicious patterns and calculates
a weighted risk score from 0 to 100. The browser displays the result.

IMPORTANT AI NOTE
-----------------
This is an educational AI-inspired rule-based detector, not a trained
machine-learning model and not a production security product. It can miss
unknown attacks and can flag harmless text. Do not use it as the only
protection for a real system.

SAMPLE TESTS
------------
Safe: Normal user login from the company portal.
SQL injection: ' OR '1'='1
XSS: <script>alert("test")</script>
Brute force: enter 8 in failed login attempts.

COMMON ERRORS
-------------
'No module named flask':
    Run: pip install -r requirements.txt

'Address already in use':
    Stop another server using port 5000, or change the port in backend.py.

Page cannot connect:
    Confirm python backend.py is still running and open
    http://127.0.0.1:5000 in the browser.

'Failed login attempts must be a whole number':
    Enter a non-negative whole number.

The Flask debug server is for local development only. Do not expose it
to the public internet.
