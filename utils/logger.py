import time
import sys

def log(msg):
    print(f"[ForgeGuard] {msg}", flush=True)

def step(msg):
    print(f"\n⚡ {msg}...", flush=True)

def done(msg="Done"):
    print(f"✅ {msg}", flush=True)

def warn(msg):
    print(f"⚠️ {msg}", flush=True)

def error(msg):
    print(f"❌ {msg}", flush=True)