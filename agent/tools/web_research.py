import urllib.request
import urllib.parse
import re
from html import unescape


def clean_text(text):
    text = unescape(text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def web_search(query, max_results=8):

    encoded_query = urllib.parse.quote(query)

    url = (
        "https://html.duckduckgo.com/html/"
        f"?q={encoded_query}"
    )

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

        results = []

        # Find DuckDuckGo result blocks
        blocks = re.findall(
            r'<div class="result.*?</div>\s*</div>',
            html,
            re.IGNORECASE | re.DOTALL
        )

        for block in blocks:

            link_match = re.search(
                r'class="result__a"[^>]*href="([^"]+)"',
                block,
                re.IGNORECASE
            )

            title_match = re.search(
                r'class="result__a"[^>]*>(.*?)</a>',
                block,
                re.IGNORECASE | re.DOTALL
            )

            snippet_match = re.search(
                r'class="result__snippet"[^>]*>(.*?)</',
                block,
                re.IGNORECASE | re.DOTALL
            )

            if not link_match or not title_match:
                continue

            link = unescape(
                link_match.group(1)
            )

            title = clean_text(
                title_match.group(1)
            )

            snippet = ""

            if snippet_match:
                snippet = clean_text(
                    snippet_match.group(1)
                )

            results.append({
                "title": title,
                "url": link,
                "snippet": snippet
            })

            if len(results) >= max_results:
                break

        # Fallback parser if blocks were not detected
        if not results:

            links = re.findall(
                r'class="result__a"[^>]*href="([^"]+)"',
                html,
                re.IGNORECASE
            )

            titles = re.findall(
                r'class="result__a"[^>]*>(.*?)</a>',
                html,
                re.IGNORECASE | re.DOTALL
            )

            for link, title in zip(
                links,
                titles
            ):

                results.append({
                    "title": clean_text(title),
                    "url": unescape(link),
                    "snippet": ""
                })

                if len(results) >= max_results:
                    break

        if not results:

            return [{
                "error": (
                    "Search engine returned no readable results."
                )
            }]

        return results

    except Exception as error:

        return [{
            "error": str(error)
        }]