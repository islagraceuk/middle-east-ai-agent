import urllib.request
from html import unescape
import re


def clean_text(text):
    text = unescape(text)

    text = re.sub(
        r"<script.*?</script>",
        " ",
        text,
        flags=re.IGNORECASE | re.DOTALL
    )

    text = re.sub(
        r"<style.*?</style>",
        " ",
        text,
        flags=re.IGNORECASE | re.DOTALL
    )

    text = re.sub(
        r"<.*?>",
        " ",
        text,
        flags=re.DOTALL
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


def read_website(url, max_chars=12000):

    if url.startswith("//"):
        url = "https:" + url

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 "
                "(Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 "
                "(KHTML, like Gecko) "
                "Chrome/151.0 Safari/537.36"
            )
        }
    )

    try:

        with urllib.request.urlopen(
            request,
            timeout=20
        ) as response:

            html = response.read().decode(
                "utf-8",
                errors="ignore"
            )

        text = clean_text(html)

        return text[:max_chars]

    except Exception as error:

        return f"Website reading error: {error}"