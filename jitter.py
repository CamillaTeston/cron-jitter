#!/usr/bin/env python3
import hashlib, sys

def jitter_daily(seed: str) -> str:
    h = int(hashlib.sha256(seed.encode()).hexdigest(), 16)
    minute = h % 60
    hour = (h // 60) % 24
    return f"{minute} {hour} * * *"

if __name__ == "__main__":
    print(jitter_daily(sys.argv[1] if len(sys.argv) > 1 else "default"))
