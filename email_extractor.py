import re
import sys
from typing import List
from urllib.request import urlopen


def extract_emails(url: str) -> List[str]:
    """Fetches the page at ``url`` and returns a list of discovered email addresses."""
    with urlopen(url) as response:
        content = response.read().decode()
    return re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", content)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python email_extractor.py <url>")
        sys.exit(1)
    for email in extract_emails(sys.argv[1]):
        print(email)
