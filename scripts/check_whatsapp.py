#!/usr/bin/env python3
"""
Check recent WhatsApp messages from wacli SQLite DB.
Run `gtimeout 20 wacli sync || true` before calling this.
Usage: python3 check_whatsapp.py
"""
import sqlite3
import time
import os

DB_PATH = os.path.expanduser("~/.wacli/wacli.db")
HOURS = 6  # look back window

def best_text(row):
    """Return best available message text using fallback chain."""
    return (row["text"] or row["display_text"]
            or row["media_caption"] or row["media_type"] or "(no text)")

def main():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    since = int(time.time()) - HOURS * 3600  # ts is Unix SECONDS

    rows = conn.execute(
        """
        SELECT m.*, c.name as chat_name
        FROM messages m
        LEFT JOIN chats c ON m.chat_id = c.id
        WHERE m.ts >= ?
        ORDER BY m.ts DESC
        """,
        (since,)
    ).fetchall()

    print(f"WhatsApp messages in last {HOURS}h: {len(rows)}\n")
    for row in rows:
        t = time.strftime("%Y-%m-%d %H:%M", time.localtime(row["ts"]))
        direction = "← IN" if not row["from_me"] else "→ OUT"
        sender = row["chat_name"] or row["chat_id"] or "unknown"
        print(f"[{t}] {direction} {sender}: {best_text(row)[:120]}")

    conn.close()

if __name__ == "__main__":
    main()
