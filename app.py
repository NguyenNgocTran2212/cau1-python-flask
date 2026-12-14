import os
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <title>Cau 1 - Python Flask CI/CD</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 720px; margin: 40px auto; line-height: 1.6; }
    .card { border: 1px solid #ddd; border-radius: 10px; padding: 24px; background: #f9fafb; }
    .badge { background: #2563eb; color: #fff; padding: 4px 10px; border-radius: 6px; font-size: 13px; }
  </style>
</head>
<body>
  <div class="card">
    <span class="badge">CI/CD GitHub Actions - Python Flask</span>
    <h1>Ung dung Python Flask - De 02</h1>
    <p>Trang web da duoc deploy tu dong tu nhanh <b>main</b> cua GitHub!</p>
    <p>Phien ban hien tai: <b>v1.1 (CI/CD Auto Deploy)</b></p>
  </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
