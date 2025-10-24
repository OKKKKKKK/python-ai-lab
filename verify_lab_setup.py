import sys
import os
import subprocess
from importlib.metadata import distribution, PackageNotFoundError

# 1️⃣ Check Python version
print("Python version:", sys.version)

# 2️⃣ Check if virtual environment is active
if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
    print("✅ Virtual environment is active:", sys.prefix)
else:
    print("❌ Virtual environment is NOT active!")

# 3️⃣ List of core lab packages
packages = [
    "openai",
    "langchain",
    "langgraph",
    "semantic-kernel",
    "chromadb",
    "pgvector",
    "tiktoken",
    "fastapi",
    "uvicorn",
    "requests",
    "pandas"
]

missing = []
for pkg in packages:
    try:
        distribution(pkg)
    except PackageNotFoundError:
        missing.append(pkg)

if not missing:
    print("✅ All Python libraries installed")
else:
    print("❌ Missing Python packages:", ", ".join(missing))

# 4️⃣ Check Rust + Cargo (optional)
def check_rust():
    try:
        rust_version = subprocess.check_output(["rustc", "--version"], text=True)
        cargo_version = subprocess.check_output(["cargo", "--version"], text=True)
        print("✅ Rust installed:", rust_version.strip())
        print("✅ Cargo installed:", cargo_version.strip())
    except Exception:
        print("⚠️ Rust or Cargo not installed or not in PATH")

check_rust()

# 5️⃣ Check OpenAI API key
if os.getenv("OPENAI_API_KEY"):
    print("✅ OPENAI_API_KEY is set")
else:
    print("⚠️ OPENAI_API_KEY not found in environment variables")
