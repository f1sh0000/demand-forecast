import json, os, time, urllib.parse, urllib.request
from datetime import date

API = os.environ.get("NAROU_API", "https://api.syosetu.com/novelapi/api/")
TAGS = {"異世界転生": "異世界転生", "悪役令嬢": "悪役令嬢", "チート": "チート", "追放": "追放",
        "溺愛": "溺愛", "TS（性転換）": "TS", "憑依転生": "憑依", "ループ転生": "ループ",
        "医療ファンタジー": "医療", "勘違い": "勘違い", "知識チート": "知識チート",
        "婚約破棄": "婚約破棄", "ざまぁ": "ざまぁ", "スローライフ": "スローライフ",
        "ダンジョン": "ダンジョン", "百合": "百合", "暴君受け": "暴君", "モフモフ": "モフモフ",
        "内政": "内政", "逆ハーレム": "逆ハーレム"}

def query(**p):
    url = API + "?" + urllib.parse.urlencode({"out": "json", **p})
    req = urllib.request.Request(url, headers={"User-Agent": "demand-forecast-demo/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def main():
    out = {"fetched_at": date.today().isoformat(), "total": query(lim=1)[0]["allcount"], "tags": []}
    for name, word in TAGS.items():
        time.sleep(2)
        d = query(word=word, keyword=1, order="hyoka", lim=20)
        works = d[1:]
        n = max(1, len(works))
        out["tags"].append({
            "tag": name,
            "allcount": d[0]["allcount"],
            "top20_fav_avg": round(sum(w.get("fav_novel_cnt", 0) for w in works) / n),
            "top20_point_avg": round(sum(w.get("global_point", 0) for w in works) / n),
        })
        print(name, d[0]["allcount"])
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
