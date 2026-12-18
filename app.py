import os
import random
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

CAPTIONS = [
    "Take a deep breath. Everything is going to be okay.",
    "Reminder: You are doing great. Here is a cat.",
    "Debugging can wait 10 seconds. Enjoy the floof.",
    "No thoughts, just whiskers.",
    "Certified 100% pure serotonin.",
    "You earned a break. Pet the screen gently.",
    "Drink some water. The cat insists.",
    "Small progress is still progress. Have a purr."
]

class EyeBleachHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self._send_html(200, "ok")
            return

        if self.path != "/":
            self._send_html(404, "<h1>404 - No cats here! Go back to <a href='/'>/</a></h1>")
            return

        caption = random.choice(CAPTIONS)
        cache_buster = int(time.time() * 1000)
        cat_url = "https://cataas.com" + "/cat?t=" + str(cache_buster)
        fallback_url = "https://placecats.com" + "/480/360?t=" + str(cache_buster)

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Eye Bleach 🐾</title>
  <style>
    body {{
      margin: 0;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      background: #121212;
      color: #f5f5f5;
      font-family: system-ui, -apple-system, sans-serif;
      text-align: center;
      padding: 1.5rem;
    }}
    .card {{
      background: #1e1e1e;
      padding: 2rem;
      border-radius: 16px;
      max-width: 480px;
      width: 100%;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
    }}
    h1 {{ margin: 0 0 0.4rem; font-size: 1.8rem; }}
    p.subtitle {{ color: #aaaaaa; margin: 0 0 1.5rem; font-size: 0.95rem; }}
    img {{
      width: 100%;
      max-height: 360px;
      object-fit: cover;
      border-radius: 12px;
      background: #2a2a2a;
    }}
    p.caption {{
      margin: 1.2rem 0 1.5rem;
      font-size: 1.05rem;
      font-style: italic;
      color: #e0e0e0;
    }}
    button {{
      background: #ff7b54;
      color: #121212;
      border: none;
      padding: 0.8rem 1.6rem;
      font-size: 1rem;
      font-weight: 700;
      border-radius: 999px;
      cursor: pointer;
      transition: transform 0.15s ease, background 0.15s ease;
    }}
    button:hover {{ background: #ff9472; transform: scale(1.03); }}
  </style>
</head>
<body>
  <div class="card">
    <h1>Eye Bleach 🐾</h1>
    <p class="subtitle">When you need some happiness in your life.</p>
    <img src="{cat_url}" onerror="this.onerror=null; this.src='{fallback_url}';" alt="A cute random cat">
    <p class="caption">"{caption}"</p>
    <button onclick="window.location.reload()">More Eye Bleach</button>
  </div>
</body>
</html>"""
        self._send_html(200, html)

    def _send_html(self, code: int, html: str):
        body = html.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    server = HTTPServer(("0.0.0.0", port), EyeBleachHandler)
    print(f"eye-bleach listening on port {port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down eye-bleach.", flush=True)
