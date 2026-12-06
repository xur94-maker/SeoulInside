import html
import json
import re
import time
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = "https://seoulinside.substack.com"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; SeoulInsideReadmeBot/1.0)"}
CACHE = Path("titles.json")
README = Path("README.md")
START = "<!-- POSTS:START -->"
END = "<!-- POSTS:END -->"


def get(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def collect(url, out):
    root = ET.fromstring(get(url))
    for node in root:
        loc = node.findtext("{*}loc")
        if not loc:
            continue
        if root.tag.endswith("sitemapindex"):
            collect(loc, out)  # 하위 sitemap이 있으면 따라감
        elif "/p/" in loc:
            out[loc] = node.findtext("{*}lastmod") or ""


def fetch_title(url):
    page = get(url)
    m = re.search(r'<meta property="og:title" content="([^"]+)"', page)
    if m:
        return html.unescape(m.group(1))
    return url.rsplit("/", 1)[-1]


posts = {}
collect(BASE + "/sitemap.xml", posts)
if not posts:
    raise SystemExit("sitemap에서 글을 찾지 못했어요. 중단합니다.")

cache = json.loads(CACHE.read_text("utf-8")) if CACHE.exists() else {}
for url, lastmod in posts.items():
    if url not in cache or cache[url]["lastmod"] != lastmod:
        try:
            cache[url] = {"lastmod": lastmod, "title": fetch_title(url)}
        except Exception as e:
            print("제목 가져오기 실패:", url, e)
            if url not in cache:
                cache[url] = {"lastmod": lastmod, "title": url.rsplit("/", 1)[-1]}
        time.sleep(0.5)

cache = {u: cache[u] for u in posts}  # 삭제된 글 정리
CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), "utf-8")

ordered = sorted(posts, key=lambda u: cache[u]["lastmod"], reverse=True)
block = "\n\n".join(f"[{cache[u]['title']}]({u})" for u in ordered)

text = README.read_text("utf-8")
pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
if not pattern.search(text):
    raise SystemExit("README에 POSTS:START / POSTS:END 표시가 없어요.")
new_text = pattern.sub(lambda m: f"{START}\n\n{block}\n\n{END}", text)
README.write_text(new_text, "utf-8")
print(f"완료: 글 {len(ordered)}개")
