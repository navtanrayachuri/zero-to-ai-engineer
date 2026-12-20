"""Week 1 lesson: your developer environment, and how the web works.

Run it from this folder:   python lesson.py
Then run it again inside a virtual environment and compare the output.
"""
import os
import platform
import socket
import sys
import time
from urllib.parse import urlparse

# 1. Which Python is running? ------------------------------------------------
# sys.executable is the exact interpreter file. Inside a virtual environment it
# lives in .venv/, so each project can have its own packages.
print("Python version :", platform.python_version())
print("Interpreter    :", sys.executable)

# sys.prefix points at the active environment; sys.base_prefix at the Python it
# was created from. If they differ, a virtual environment is active.
in_venv = sys.prefix != sys.base_prefix
print("In a venv?     :", in_venv)
if not in_venv:
    print("  Tip: create one with   uv venv   (or python -m venv .venv)")
    print("       then activate:    source .venv/bin/activate   (Windows: .venv\\Scripts\\activate)")

# 2. Where am I? -------------------------------------------------------------
# The terminal and Python share the idea of a "current working directory".
print("\nOperating system:", platform.system(), platform.release())
print("Current folder   :", os.getcwd())
print("Files here       :", sorted(os.listdir("."))[:10])

# 3. Anatomy of a URL ----------------------------------------------------------
url = "https://github.com/navtanrayachuri/ai-engineering-roadmap?tab=readme"
parts = urlparse(url)
print("\nURL parts:")
print("  scheme :", parts.scheme, "  (the protocol: HTTPS = HTTP + encryption)")
print("  host   :", parts.netloc, "  (DNS turns this name into an IP address)")
print("  path   :", parts.path, "  (which resource on that server)")
print("  query  :", parts.query, "  (extra options)")

# 4. DNS: names to numbers -------------------------------------------------------
# Every request starts with a DNS lookup. This needs internet access.
try:
    start = time.perf_counter()
    ip = socket.gethostbyname(parts.hostname or "github.com")
    ms = (time.perf_counter() - start) * 1000
    print(f"\nDNS lookup: {parts.hostname} -> {ip} in {ms:.1f} ms")
except OSError as err:
    print("\nDNS lookup failed (are you offline?):", err)

# 5. Latency vs. throughput --------------------------------------------------------
# Latency = how long ONE thing takes. Throughput = how MANY things per second.
start = time.perf_counter()
total = sum(range(1_000_000))
seconds = time.perf_counter() - start
print(f"\nAdding 1,000,000 numbers took {seconds * 1000:.1f} ms (latency)")
print(f"That is about {1_000_000 / seconds:,.0f} additions per second (throughput)")
