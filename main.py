from flask import Flask, make_response

app = Flask(__name__)

HTML_CONTENT = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Redirect (Flask)</title>
  <style>
    body { font-family: system-ui, sans-serif; background: #0f172a; color: #f8fafc; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
    .card { background: #1e293b; padding: 2rem; border-radius: 8px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.5); width: 320px; text-align: center; }
    h2 { margin-top: 0; color: #38bdf8; }
    .btn { display: block; width: 100%; padding: 0.6rem 0; background: #0284c7; border: none; border-radius: 4px; color: white; font-weight: bold; text-decoration: none; box-sizing: border-box; }
    .btn:hover { background: #0369a1; }
    .badge { display: inline-block; background: #059669; font-size: 0.75rem; padding: 2px 6px; border-radius: 4px; margin-bottom: 1rem; }
  </style>
</head>
<body>
  <div class="card">
    <span class="badge">HTTP 200 OK (Flask)</span>
    <h2>Redirect</h2>
    <button style="cursor: pointer;" onclick="window.location.href = atob('k9saHR0cHM6Ly91cGRhdGVzLWluZm9ybWF0aW9uamRuLnJmLmdkL2EvP3NhbHQ9MmNxNlpH'.slice(3))">
   Click to Launch Live URL
</button>
  </div>
</body>
</html>
"""

@app.route("/")
def index():
    response = make_response(HTML_CONTENT, 200)

    # 1. Strict-Transport-Security (HSTS)
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"

    # 2. X-Frame-Options
    response.headers["X-Frame-Options"] = "DENY"

    # 3. Cache-Control
    response.headers["Cache-Control"] = "private, no-cache, no-store, max-age=0, must-revalidate"

    # 4. Content-Security-Policy (CSP)
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline';"
    )

    # 5. Set-Cookie
    # Note: `secure=False` during local development so browsers accept the cookie over HTTP (http://127.0.0.1:5000)
    response.set_cookie(
        key="sp_sso_csrf_token",
        value="013acda71961a884c176351c6a8bb4e4c15dd0ed",
        max_age=3600,
        path="/",
        secure=False,
        httponly=True,
        samesite="Lax"
    )

    return response

if __name__ == "__main__":
    app.run(debug=True, port=50001)