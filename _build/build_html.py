#!/usr/bin/env python3
"""
Build the single-file HTML wrapper for daily-coloring-app.

Reads the JSX, strips ES module syntax (import/export), and embeds the body
into an HTML scaffold that loads React + Babel from CDN.

The pieces/ folder lives alongside the HTML and is fetched at runtime.
"""
import re, os, sys

JSX_PATH = '../daily-coloring-app.jsx'
HTML_OUT = '../index.html'

with open(JSX_PATH) as f:
    jsx = f.read()

# 1. Strip the React import line — React/hooks are on window from CDN
jsx = re.sub(
    r"^import React.*?from 'react';\n",
    "const { useState, useEffect, useRef, useCallback } = React;\n",
    jsx, count=1, flags=re.MULTILINE
)

# 2. Strip "export default" — keep the function declaration as-is, scoped to script
jsx = jsx.replace('export default function DailyColoringApp()', 'function DailyColoringApp()')

# 3. Verify those transforms applied
assert "import React" not in jsx, "import strip failed"
assert "export default" not in jsx, "export strip failed"

# Build the HTML scaffold
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover" />
  <meta name="theme-color" content="#F3E9DD" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  <meta name="mobile-web-app-capable" content="yes" />
  <title>Daily Coloring</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600;9..144,700&family=DM+Sans:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    html, body {{
      margin: 0; padding: 0;
      background: #F3E9DD;
      font-family: "DM Sans", system-ui, sans-serif;
      overscroll-behavior: none;
      -webkit-tap-highlight-color: transparent;
    }}
    #root {{ min-height: 100vh; min-height: 100dvh; }}
    /* Initial paint while the JS bundle parses + Babel compiles */
    #initial-loader {{
      position: fixed; inset: 0;
      display: flex; align-items: center; justify-content: center;
      gap: 10px;
      background: #F3E9DD;
      z-index: 9999;
    }}
    #initial-loader .dot {{
      width: 12px; height: 12px; border-radius: 50%;
      background: #8A7868;
      animation: il-bounce 1.2s infinite ease-in-out both;
    }}
    #initial-loader .dot:nth-child(2) {{ animation-delay: 0.15s; }}
    #initial-loader .dot:nth-child(3) {{ animation-delay: 0.30s; }}
    @keyframes il-bounce {{
      0%, 80%, 100% {{ transform: scale(0.4); opacity: 0.4; }}
      40% {{ transform: scale(1); opacity: 1; }}
    }}
  </style>
</head>
<body>
  <div id="initial-loader">
    <div class="dot"></div>
    <div class="dot"></div>
    <div class="dot"></div>
  </div>
  <div id="root"></div>

  <!-- React 18 + Babel standalone from CDN -->
  <script crossorigin src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
  <script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
  <script src="https://unpkg.com/@babel/standalone@7.24.7/babel.min.js"></script>

  <!-- App source (Babel compiles JSX at load time) -->
  <script type="text/babel" data-presets="react">
{jsx}

// Mount
const container = document.getElementById('root');
const root = ReactDOM.createRoot(container);
root.render(React.createElement(DailyColoringApp));

// Remove initial loader once we've kicked off React
const loader = document.getElementById('initial-loader');
if (loader) loader.style.display = 'none';
  </script>
</body>
</html>
"""

with open(HTML_OUT, 'w') as f:
    f.write(html)

size = os.path.getsize(HTML_OUT)
print(f"Wrote {HTML_OUT}")
print(f"Size: {size:,} bytes = {size/1024:.0f} KB")
