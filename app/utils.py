import re

def normalize_phone(p: str) -> str:
    if not p:
        return p
    # keep leading + and digits
    s = re.sub(r"[^\d+]", "", p)
    # optional: ensure leading + for international numbers
    if s and not s.startswith("+"):
        return "+" + s
    return s
