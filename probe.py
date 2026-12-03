import json, urllib.parse
from common import get_json, get_json_raw
m = get_json("/v2/leaderboard", {"category":"overall","time_period":"month","sort_by":"PNL","limit":100}) or []
a = get_json("/v2/leaderboard", {"category":"overall","time_period":"all","sort_by":"PNL","limit":100}) or []
print("row keys:", sorted(m[0].keys()) if m else None)
alls = {(r.get("user_id") or "").lower() for r in a}
test = [(r.get("user_id") or "").lower() for r in m if (r.get("user_id") or "").lower() not in alls][:3]
print("test wallets", test)
for w in test:
    for path, p in [("/v2/leaderboard", {"category":"overall","time_period":"all","sort_by":"PNL","user":w,"limit":1}),
                    ("/v2/leaderboard", {"category":"overall","time_period":"all","sort_by":"PNL","user_id":w,"limit":1}),
                    ("/v2/leaderboard", {"category":"overall","time_period":"all","sort_by":"PNL","address":w,"limit":1}),
                    ("/v2/leaderboard", {"category":"overall","time_period":"all","sort_by":"PNL","wallet":w,"limit":1}),
                    ("/v1/leaderboard", {"category":"OVERALL","timePeriod":"ALL","orderBy":"PNL","user":w,"limit":1}),
                    ("/v2/leaderboard", {"category":"overall","time_period":"all","sort_by":"PNL","limit":100,"offset":100}),]:
        raw = get_json_raw(path, p)
        s = json.dumps(raw)[:400]
        print(path, {k:v for k,v in p.items() if k not in ("category","sort_by")}, "->", s, "| match:", w in s.lower())
