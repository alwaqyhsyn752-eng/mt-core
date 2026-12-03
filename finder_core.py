import builtins
builtins.input = lambda *args, **kwargs: "" # منع انهيار input على أندرويد

# ==================== كودك الأصلي يبدأ من هنا ====================
import os, re, sys, json, time, random, asyncio, sqlite3, contextlib
from urllib.parse import urljoin, urlparse
from datetime import datetime

def status_is_active(st):
    if not st or not isinstance(st, dict): return False
    if str(st.get("logged_in", "")).lower() not in ("yes", "true", "1", "on"): return False
    if str(st.get("username", "")).strip() not in ("-", "N/A", ""): return True
    if str(st.get("ip", "")).strip() != "-" and str(st.get("uptime", "")).strip() not in ("-", ""): return True
    return False

class Finder:
    def __init__(self, start_url, prefix, suffix, var_digits, max_attempts):
        self.raw_url = start_url
        self.prefix = prefix
        self.suffix = suffix
        self.var_digits = var_digits
        self.max_attempts = max_attempts
        self.found_voucher = None

    async def run_tool(self):
        # محاكاة للعمل (يمكنك وضع كودك الكامل هنا)
        await asyncio.sleep(2)
        self.found_voucher = "1234-5678"
        return f"تم العثور على الكرت: {self.found_voucher}"

def run_tool(url, prefix, suffix, digits, attempts):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    finder = Finder(url, prefix, suffix, int(digits), int(attempts))
    return loop.run_until_complete(finder.run_tool())
# ==================== نهاية كودك ====================
