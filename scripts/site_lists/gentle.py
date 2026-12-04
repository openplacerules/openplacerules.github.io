"""Gentle sequential fetcher: one request at a time, >=2 s pause, honest UA, on-disk cache."""
import hashlib, os, time, urllib.request, sys
UA = "OpenPlaceRules-research/1.0 (+https://openplacerules.org; hello@openplacerules.org) site-list check, one request at a time"
CACHE = "/workspace/gb21/cache"
_last = [0.0]
def get(url, pause=2.0):
    k = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + ".html")
    if os.path.exists(k):
        return open(k, encoding="utf-8", errors="ignore").read()
    wait = _last[0] + pause - time.time()
    if wait > 0: time.sleep(wait)
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-GB,en;q=0.9"}), timeout=40)
        body = r.read().decode("utf-8", "ignore")
    except Exception as e:
        _last[0] = time.time(); print("ERR", url, e, file=sys.stderr); return None
    _last[0] = time.time()
    open(k, "w", encoding="utf-8").write(body)
    return body
