"""Set the Quarto site URL from GitHub Pages metadata in the CI checkout."""
import os
import re
from pathlib import Path
from urllib.parse import urlparse

url = os.environ.get("PAGES_URL", "").rstrip("/")
parsed = urlparse(url)
if parsed.scheme != "https" or not parsed.netloc or parsed.query or parsed.fragment:
    raise SystemExit("PAGES_URL must be an HTTPS site URL")
config = Path("_quarto.yml")
source = config.read_text(encoding="utf-8")
updated, count = re.subn(
    r'(?m)^  site-url: ".*"$', f'  site-url: "{url}/"', source
)
if count != 1:
    raise SystemExit("Expected exactly one site-url in _quarto.yml")
config.write_text(updated, encoding="utf-8")
