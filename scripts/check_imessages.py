#!/usr/bin/env python3
"""
Check recent iMessages via BlueBubbles REST API.
Usage: python3 check_imessages.py
"""
import re
import time
import requests

BB_URL = "http://localhost:1234"
BB_PASSWORD = "your_bluebubbles_password"  # replace or load from env

HEADERS = {"Content-Type": "application/json"}
PARAMS = {"password": BB_PASSWORD}

def get_contacts():
    """Fetch all contacts and build a lookup dict keyed by normalized number/email."""
    resp = requests.get(f"{BB_URL}/api/v1/contact", params=PARAMS)
    contacts = {}
    for c in resp.json().get("data", []):
        name = c.get("displayName") or c.get("firstName", "") + " " + c.get("lastName", "")
        name = name.strip() or "Unknown"
        for addr in c.get("addresses", []):
            raw = addr.get("address", "")
            # Index by normalized form
            norm = re.sub(r"[^\d+]", "", raw)
            contacts[norm] = name
            contacts[raw.lower()] = name  # email handles
            # Also index without +1 country code
            if norm.startswith("+1") and len(norm) == 12:
                contacts[norm[2:]] = name
    return contacts

def resolve(addr, contacts):
    norm = re.sub(r"[^\d+]", "", addr)
    return (contacts.get(norm)
            or contacts.get(addr.lower())
            or contacts.get(norm.lstrip("+1") if norm.startswith("+1") else norm)
            or addr)

def get_recent_messages(days=3):
    after_ms = int((time.time() - days * 86400) * 1000)
    body = {
        "limit": 300,
        "sort": "DESC",
        "after": after_ms,
        "with": ["chats", "chat.participants"]
    }
    resp = requests.post(f"{BB_URL}/api/v1/message/query", json=body, params=PARAMS)
    return resp.json().get("data", [])

def main():
    contacts = get_contacts()
    messages = get_recent_messages(days=3)
    print(f"Fetched {len(messages)} recent messages\n")
    for msg in messages[:30]:
        sender_addr = (msg.get("handle") or {}).get("address", "unknown")
        sender = resolve(sender_addr, contacts)
        text = (msg.get("text") or msg.get("displayText")
                or msg.get("mediaCaption") or msg.get("mediaType") or "(no text)")
        ts = msg.get("dateCreated", 0) / 1000  # BlueBubbles returns ms
        t = time.strftime("%Y-%m-%d %H:%M", time.localtime(ts))
        direction = "← IN" if not msg.get("isFromMe") else "→ OUT"
        print(f"[{t}] {direction} {sender}: {text[:100]}")

if __name__ == "__main__":
    main()
