"""장소 CSV로 구글 My Maps에 불러올 KML을 만든다 (레이어별 파일 + 전체 합본).

사용법:
    python build_kml.py places.csv 출력폴더 --title "오사카 2027.03"

CSV 열 (UTF-8, 첫 줄 헤더):
    layer       레이어 키 (예: d1, d2, base, opt). 파일 이름에도 쓰인다.
    layer_name  레이어 표시 이름 (예: "12/18(금) 도착"). 같은 layer면 첫 값만 쓴다.
    color       핀·선 색 RRGGBB (예: E53935). 같은 layer면 첫 값만 쓴다.
    route       1이면 같은 레이어 안에서 이 핀들을 CSV 순서대로 직선으로 잇는다.
    name        핀 이름 (예: "② 저녁 · 라멘 가게")
    lat, lng    좌표
    query       구글 지도 검색어 (예: "一蘭 道頓堀"). 메모에 지도 링크로 붙는다. 비워도 된다.
    notes       메모. 줄은 " | "로 나눈다 (예: "🕒 20:00 예약 | ⭐ 타베로그 3.37").

같은 장소(숙소 등)를 한 레이어에서 여러 번 쓰면 핀은 처음 한 번만 찍고, 선에는 매번 포함한다.
좌표가 없는 행은 건너뛰고 마지막에 목록을 출력한다.
"""
import argparse
import csv
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape

ICON = "https://www.gstatic.com/mapspro/images/stock/503-wht-blank_maps.png"


def kml_color(rgb: str, alpha: str = "ff") -> str:
    rgb = rgb.strip().lstrip("#") or "000000"
    return alpha + rgb[4:6] + rgb[2:4] + rgb[0:2]


def wrap(title: str, styles: str, body: str) -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n<kml xmlns="http://www.opengis.net/kml/2.2">\n<Document>\n'
        f"  <name>{escape(title)}</name>\n{styles}{body}</Document>\n</kml>\n"
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_path")
    ap.add_argument("out_dir")
    ap.add_argument("--title", default="여행 지도")
    args = ap.parse_args()

    with open(args.csv_path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    layers: dict[str, dict] = {}
    for r in rows:
        key = r["layer"].strip()
        lay = layers.setdefault(key, {"name": r.get("layer_name") or key, "color": r.get("color") or "000000", "rows": []})
        lay["rows"].append(r)

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    missing, folders = [], []

    for i, (key, lay) in enumerate(layers.items(), start=1):
        pin_id, line_id = f"pin_{key}", f"line_{key}"
        styles = (
            f'  <Style id="{pin_id}"><IconStyle><color>{kml_color(lay["color"])}</color><scale>1.1</scale>'
            f"<Icon><href>{ICON}</href></Icon></IconStyle></Style>\n"
            f'  <Style id="{line_id}"><LineStyle><color>{kml_color(lay["color"], "cc")}</color><width>4</width></LineStyle></Style>\n'
        )
        body, route_pts, seen = "", [], set()
        for r in lay["rows"]:
            lat, lng = (r.get("lat") or "").strip(), (r.get("lng") or "").strip()
            if not lat or not lng:
                missing.append(f"{key}: {r.get('name')}")
                continue
            coord = f"{lng},{lat},0"
            if (r.get("route") or "").strip() == "1":
                route_pts.append(coord)
            if coord in seen:
                continue
            seen.add(coord)
            lines = [s.strip() for s in (r.get("notes") or "").split("|") if s.strip()]
            if (r.get("query") or "").strip():
                lines.append("https://www.google.com/maps/search/?api=1&query=" + quote(r["query"].strip()))
            desc = "<br>".join(escape(s) for s in lines)
            body += (
                f"    <Placemark>\n      <name>{escape(r['name'])}</name>\n"
                f"      <description><![CDATA[{desc}]]></description>\n"
                f"      <styleUrl>#{pin_id}</styleUrl>\n"
                f"      <Point><coordinates>{coord}</coordinates></Point>\n    </Placemark>\n"
            )
        if len(route_pts) > 1:
            body += (
                f"    <Placemark>\n      <name>{escape(lay['name'])} 동선</name>\n"
                "      <description>직선 = 이동 순서 (실제 경로·시각은 노션 일정)</description>\n"
                f"      <styleUrl>#{line_id}</styleUrl>\n"
                f"      <LineString><tessellate>1</tessellate><coordinates>{' '.join(route_pts)}</coordinates></LineString>\n    </Placemark>\n"
            )
        (out / f"{i:02d}_{key}.kml").write_text(wrap(lay["name"], styles, body), encoding="utf-8")
        folders.append((lay["name"], styles, body))

    all_styles = "".join(s for _, s, _ in folders)
    all_body = "".join(f"  <Folder>\n    <name>{escape(n)}</name>\n{b}  </Folder>\n" for n, _, b in folders)
    (out / "00_전체_합본.kml").write_text(wrap(args.title, all_styles, all_body), encoding="utf-8")

    print(f"레이어 {len(folders)}개, KML {len(folders) + 1}개 → {out}")
    if missing:
        print("좌표 없어서 뺀 행:", ", ".join(missing))


if __name__ == "__main__":
    main()
