"""
Facebook Live Order Bot
=======================
ចាប់ comments ពី Facebook Live → ផ្ញើទៅ Telegram

Setup:
1. pip install -r requirements.txt
2. Copy .env.example → .env ហើយបំពេញ tokens
3. python bot.py
"""

import os
import re
import time
import logging
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("bot.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
log = logging.getLogger(__name__)

# ═══════════════════════════════════════════
# CONFIG ពី .env
# ═══════════════════════════════════════════
FB_PAGE_ACCESS_TOKEN = os.getenv("FB_PAGE_ACCESS_TOKEN")
FB_LIVE_VIDEO_ID     = os.getenv("FB_LIVE_VIDEO_ID")   # Video ID នៃ live session
TELEGRAM_BOT_TOKEN   = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID     = os.getenv("TELEGRAM_CHAT_ID")
POLL_INTERVAL        = int(os.getenv("POLL_INTERVAL", "5"))  # seconds

# ═══════════════════════════════════════════
# REGEX — detect order codes
# Supports: #001  #A12  #001x2  #001 x2  #001X3
# ═══════════════════════════════════════════
ORDER_PATTERN = re.compile(
    r"#([A-Za-z0-9]+)"          # product code  e.g. #001 or #ABC
    r"(?:\s*[xX×]\s*(\d+))?",   # optional qty  e.g. x2 or X3
    re.IGNORECASE
)


def parse_orders(comment_text: str) -> list[dict]:
    """
    Extract all product orders from a single comment.
    Returns list of {"code": str, "qty": int}
    """
    orders = []
    for match in ORDER_PATTERN.finditer(comment_text):
        code = match.group(1).upper()
        qty  = int(match.group(2)) if match.group(2) else 1
        orders.append({"code": code, "qty": qty})
    return orders


def get_live_comments(after_cursor: str = None) -> tuple[list, str | None]:
    """
    Fetch comments from the Facebook Live video.
    Returns (comments_list, next_cursor)
    """
    url = f"https://graph.facebook.com/v19.0/{FB_LIVE_VIDEO_ID}/comments"
    params = {
        "access_token": FB_PAGE_ACCESS_TOKEN,
        "fields": "id,message,from,created_time",
        "filter": "stream",
        "limit": 100,
    }
    if after_cursor:
        params["after"] = after_cursor

    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        comments  = data.get("data", [])
        next_cur  = data.get("paging", {}).get("cursors", {}).get("after")
        return comments, next_cur
    except requests.RequestException as e:
        log.error(f"Facebook API error: {e}")
        return [], after_cursor


def send_telegram(message: str) -> bool:
    """Send a message to the Telegram chat/group."""
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "HTML",
        "disable_web_page_preview": False,
    }
    try:
        resp = requests.post(url, json=payload, timeout=10)
        resp.raise_for_status()
        return True
    except requests.RequestException as e:
        log.error(f"Telegram API error: {e}")
        return False


def build_telegram_message(comment: dict, orders: list[dict]) -> str:
    """Format the Telegram notification message."""
    sender     = comment.get("from", {})
    name       = sender.get("name", "Unknown")
    sender_id  = sender.get("id", "")
    raw_time   = comment.get("created_time", "")
    msg_text   = comment.get("message", "")

    # Format time (ISO 8601 → readable)
    try:
        dt = datetime.strptime(raw_time, "%Y-%m-%dT%H:%M:%S+0000")
        local_time = dt.strftime("%d/%m/%Y %H:%M:%S") + " (UTC)"
    except Exception:
        local_time = raw_time

    profile_link = f"https://www.facebook.com/{sender_id}" if sender_id else "N/A"

    orders_lines = "\n".join(
        f"  • <b>#{o['code']}</b>  ×{o['qty']}" for o in orders
    )

    return (
        f"🛒 <b>ORDER ថ្មី!</b>\n"
        f"━━━━━━━━━━━━━━━━━━\n"
        f"👤 <b>ឈ្មោះ:</b> {name}\n"
        f"🔗 <b>Profile:</b> <a href='{profile_link}'>{profile_link}</a>\n"
        f"🕐 <b>ពេលវេលា:</b> {local_time}\n"
        f"💬 <b>Comment:</b> {msg_text}\n"
        f"━━━━━━━━━━━━━━━━━━\n"
        f"📦 <b>Products:</b>\n{orders_lines}"
    )


def run():
    log.info("🚀 Facebook Live Order Bot started!")
    log.info(f"📺 Live Video ID : {FB_LIVE_VIDEO_ID}")
    log.info(f"🔁 Poll Interval : {POLL_INTERVAL}s")

    seen_comment_ids: set[str] = set()
    cursor = None

    # Send startup ping to Telegram
    send_telegram(
        f"✅ <b>Bot បានចាប់ផ្តើម!</b>\n"
        f"📺 Live ID: <code>{FB_LIVE_VIDEO_ID}</code>\n"
        f"🕐 {datetime.utcnow().strftime('%d/%m/%Y %H:%M:%S')} UTC"
    )

    while True:
        comments, cursor = get_live_comments(cursor)

        for comment in comments:
            cid = comment.get("id")
            if cid in seen_comment_ids:
                continue
            seen_comment_ids.add(cid)

            msg = comment.get("message", "")
            orders = parse_orders(msg)

            if orders:
                log.info(f"ORDER detected — {comment.get('from',{}).get('name')} → {orders}")
                tg_msg = build_telegram_message(comment, orders)
                ok = send_telegram(tg_msg)
                log.info("Telegram sent ✓" if ok else "Telegram FAILED ✗")

        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    # Basic config validation
    missing = [v for v in ("FB_PAGE_ACCESS_TOKEN", "FB_LIVE_VIDEO_ID",
                            "TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID")
               if not os.getenv(v)]
    if missing:
        log.error(f"Missing .env variables: {', '.join(missing)}")
        log.error("Copy .env.example → .env ហើយបំពេញ values")
        exit(1)

    run()
