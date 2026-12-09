"""段階の差の自動チェック（12/9 13:30 ユーザー指摘「色でごまかしている」→ Muse：数値が1つでも逆転したら不合格）
使い方: python3 tier_check.py シンプルのフォルダ スタンダードのフォルダ プレミアムのフォルダ
  各フォルダの下の index.html を全部（下のページも）数える。
  数えるもの：ページ数（別のindex.html＋data-pageで切り替わるページ）／写真（重なりを除く。src・背景・data-ph・video）／区切り（section）／
             予約の形（フォーム・電話・LINE・外部予約）／動き（なし・押した反応・1回だけの出現・くり返し）
  不合格：スタンダードがシンプル以下、プレミアムがスタンダード以下（ページ数・写真・区切り）。スタンダードに予約フォームがない。
         プレミアムに動き（くり返し＝自動切り替え・クロスフェード等）がない。ルールの範囲外（シンプル1ページ・写真10枚まで、スタンダード5〜6ページ・写真20枚まで、プレミアム8〜10ページ）
  終了コード：不合格があれば1"""
import os, re, sys, glob

def files(d):
    return sorted(glob.glob(os.path.join(d, "**", "index.html"), recursive=True))

def measure(d):
    fs = files(d); pages = 0; photos = set(); sections = 0; forms = 0; tel = line = ext = False; kinds = set()
    for f in fs:
        s = open(f, encoding="utf-8").read()
        body = s.split("<body", 1)[-1]
        dp = len(re.findall(r"<[a-z]+[^>]*\bdata-page\b", body))
        pages += dp or 1
        for m in re.findall(r'(?:src="|url\(["\']?|data-ph=")([^"\')]+\.(?:jpe?g|png|webp|mp4))', s):
            if not re.search(r"icon|favicon|logo", m): photos.add(m.split("?")[0])
        for m in re.findall(r'data-ph="([^"]+)"', s): photos.add("ph:" + m)
        for m in re.findall(r'https://images\.unsplash\.com/(photo-[\w-]+)', s): photos.add("unsplash:" + m)
        sections += len(re.findall(r"<section\b", body))
        forms += len(re.findall(r"<form\b", body))
        tel |= 'href="tel:' in s or 'data-f="phone"' in s
        line |= bool(re.search(r"line\.me|>LINE|LINE<|\bLINE\b", body))
        ext |= bool(re.search(r"hotpepper|tabelog|airrsv|stores\.jp", s))
        css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", s, re.S))
        js = " ".join(re.findall(r"<script[^>]*>(.*?)</script>", s, re.S))
        if re.search(r":active", css): kinds.add("押した反応")
        if "IntersectionObserver" in js: kinds.add("1回だけの出現")
        if re.search(r"infinite", css) or "setInterval" in js or "requestAnimationFrame" in js: kinds.add("くり返し")
    book = (["フォーム"] if forms else []) + (["電話"] if tel else []) + (["LINE"] if line else []) + (["外部予約"] if ext else [])
    return dict(pages=pages, photos=len(photos), sections=sections, forms=forms, book=book, motion=sorted(kinds) or ["なし"], n=len(fs))

def main(a):
    if len(a) != 3: print(__doc__); sys.exit(2)
    names = ["シンプル", "スタンダード", "プレミアム"]
    m = [measure(d) for d in a]
    for n, x in zip(names, m):
        print(f"{n}: ページ {x['pages']}／写真 {x['photos']}／区切り {x['sections']}／予約 {'・'.join(x['book']) or 'なし'}／動き {'・'.join(x['motion'])}")
    bad = []
    for k, lab in [("pages", "ページ数"), ("photos", "写真"), ("sections", "区切り")]:
        if m[1][k] <= m[0][k]: bad.append(f"{lab}：スタンダード {m[1][k]} がシンプル {m[0][k]} 以下")
        if m[2][k] <= m[1][k]: bad.append(f"{lab}：プレミアム {m[2][k]} がスタンダード {m[1][k]} 以下")
    if not m[1]["forms"]: bad.append("スタンダードに予約フォームがない")
    if "くり返し" not in m[2]["motion"]: bad.append("プレミアムに動き（自動切り替え・クロスフェード等）がない")
    if m[0]["pages"] != 1: bad.append(f"シンプルは1ページ（今 {m[0]['pages']}）")
    if m[0]["photos"] > 10: bad.append(f"シンプルの写真は10枚まで（今 {m[0]['photos']}）")
    if not 5 <= m[1]["pages"] <= 6: bad.append(f"スタンダードは5〜6ページ（今 {m[1]['pages']}）")
    if m[1]["photos"] > 20: bad.append(f"スタンダードの写真は20枚まで（今 {m[1]['photos']}）")
    if not 8 <= m[2]["pages"] <= 10: bad.append(f"プレミアムは8〜10ページ（今 {m[2]['pages']}）")
    if "くり返し" in m[1]["motion"]: bad.append("スタンダードにくり返す動きがある（1回だけの出現まで）")
    print("判定:", "合格" if not bad else "不合格")
    for b in bad: print("  ×", b)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main(sys.argv[1:])
