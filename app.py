# 神戸市バス 16・36系統 時刻表アプリ（試作）
# 灘区役所前発（阪急六甲方面）と阪急六甲発（灘区役所前方面）を1画面に表示します。
# 阪急六甲発の36系統は、途中のJR六甲道止まりと106系統を除いた阪神御影行きだけを表示します。
# 時刻表データ: 神戸市交通局 停留所発車予定時刻表（2026年4月改正）より
import json
from datetime import datetime, timedelta, date
from zoneinfo import ZoneInfo

import streamlit as st

TIMETABLE = json.loads(r'''{
 "nada": {
  "16": {
   "dest": "六甲ケーブル下行き",
   "weekday": [
    "06:27",
    "06:43",
    "06:59",
    "07:15",
    "07:27",
    "07:37",
    "07:47",
    "07:57",
    "08:07",
    "08:17",
    "08:27",
    "08:37",
    "08:47",
    "08:57",
    "09:07",
    "09:31",
    "09:43",
    "09:55",
    "10:07",
    "10:19",
    "10:31",
    "10:47",
    "11:03",
    "11:19",
    "11:43",
    "12:07",
    "12:31",
    "12:55",
    "13:19",
    "13:43",
    "14:07",
    "14:31",
    "14:55",
    "15:19",
    "15:43",
    "16:07",
    "16:31",
    "16:55",
    "17:19",
    "17:43",
    "18:07",
    "18:37",
    "19:07",
    "19:37",
    "20:07",
    "20:37",
    "21:07",
    "21:32",
    "21:57",
    "22:22",
    "22:47",
    "23:07"
   ],
   "holiday": [
    "06:32",
    "06:57",
    "07:17",
    "07:37",
    "08:07",
    "08:19",
    "08:39",
    "09:07",
    "09:43",
    "10:19",
    "10:55",
    "11:31",
    "12:07",
    "12:43",
    "13:19",
    "13:55",
    "14:31",
    "15:07",
    "15:43",
    "16:19",
    "16:55",
    "17:31",
    "18:07",
    "18:37",
    "19:07",
    "19:32",
    "19:57",
    "20:22",
    "20:47",
    "21:12",
    "21:37",
    "22:07",
    "22:37"
   ]
  },
  "36": {
   "dest": "鶴甲団地行き",
   "weekday": [
    "07:07",
    "07:23",
    "07:39",
    "07:57",
    "08:07",
    "08:19",
    "08:31",
    "08:43",
    "08:55",
    "09:19",
    "09:43",
    "10:07",
    "10:27",
    "10:47",
    "11:07",
    "11:31",
    "11:55",
    "12:19",
    "12:43",
    "13:07",
    "13:31",
    "13:55",
    "14:19",
    "14:43",
    "15:07",
    "15:31",
    "15:55",
    "16:19",
    "16:43",
    "17:07",
    "17:31",
    "17:55",
    "18:22",
    "18:52",
    "19:22",
    "19:52",
    "20:22",
    "20:52"
   ],
   "holiday": [
    "07:12",
    "07:39",
    "08:03",
    "08:31",
    "08:51",
    "09:25",
    "10:01",
    "10:37",
    "11:13",
    "11:49",
    "12:25",
    "13:01",
    "13:37",
    "14:13",
    "14:49",
    "15:25",
    "16:01",
    "16:37",
    "17:13",
    "17:49",
    "18:25",
    "19:01"
   ]
  }
 },
 "hankyu": {
  "16": {
   "dest": "阪神御影行き",
   "weekday": [
    "06:09",
    "06:27",
    "06:45",
    "07:00",
    "07:16",
    "07:23",
    "07:37",
    "07:55",
    "08:09",
    "08:27",
    "08:47",
    "09:07",
    "09:26",
    "09:46",
    "10:10",
    "10:22",
    "10:34",
    "10:58",
    "11:26",
    "11:50",
    "12:14",
    "12:38",
    "13:02",
    "13:26",
    "13:50",
    "14:14",
    "14:38",
    "15:02",
    "15:26",
    "15:50",
    "16:06",
    "16:14",
    "16:38",
    "17:02",
    "17:26",
    "17:58",
    "18:22",
    "18:55",
    "19:24",
    "19:54",
    "20:24",
    "20:59",
    "21:44",
    "22:28"
   ],
   "holiday": [
    "06:18",
    "06:42",
    "07:22",
    "07:56",
    "08:16",
    "08:24",
    "08:58",
    "09:37",
    "09:55",
    "10:31",
    "11:07",
    "11:43",
    "12:19",
    "12:55",
    "13:31",
    "14:07",
    "14:43",
    "15:19",
    "15:55",
    "16:32",
    "17:10",
    "17:46",
    "18:22",
    "19:01",
    "19:46",
    "20:11",
    "20:41",
    "21:05",
    "21:31",
    "21:56",
    "22:44"
   ]
  },
  "36": {
   "dest": "阪神御影行き",
   "weekday": [
    "06:18",
    "06:36",
    "06:50",
    "07:06",
    "07:22",
    "07:31",
    "07:45",
    "07:58",
    "08:14",
    "08:32",
    "09:00",
    "09:18",
    "09:44",
    "10:06",
    "10:32",
    "10:48",
    "11:18",
    "11:38",
    "11:56",
    "12:20",
    "12:44",
    "13:08",
    "13:32",
    "13:56",
    "14:20",
    "14:44",
    "15:08",
    "15:32",
    "15:56",
    "16:20",
    "16:44",
    "17:08",
    "17:36",
    "18:00",
    "18:45",
    "19:13",
    "19:43",
    "20:18",
    "20:47",
    "21:52"
   ],
   "holiday": [
    "07:13",
    "08:08",
    "08:32",
    "09:03",
    "09:22",
    "09:42",
    "10:18",
    "10:54",
    "11:30",
    "12:06",
    "12:42",
    "13:18",
    "13:54",
    "14:30",
    "15:06",
    "15:42",
    "16:18",
    "16:54",
    "17:30",
    "18:06",
    "18:48",
    "19:24"
   ]
  }
 }
}''')

ROUTE_COLORS = {"16": "#1565c0", "36": "#e65100"}  # 16系統=青、36系統=橙

# 日本の祝日（2026〜2027年）
HOLIDAYS = {
    date(2026, 1, 1), date(2026, 1, 12), date(2026, 2, 11), date(2026, 2, 23),
    date(2026, 3, 20), date(2026, 4, 29), date(2026, 5, 3), date(2026, 5, 4),
    date(2026, 5, 5), date(2026, 5, 6), date(2026, 7, 20), date(2026, 8, 11),
    date(2026, 9, 21), date(2026, 9, 22), date(2026, 9, 23), date(2026, 10, 12),
    date(2026, 11, 3), date(2026, 11, 23),
    date(2027, 1, 1), date(2027, 1, 11), date(2027, 2, 11), date(2027, 2, 23),
    date(2027, 3, 21), date(2027, 3, 22), date(2027, 4, 29), date(2027, 5, 3),
    date(2027, 5, 4), date(2027, 5, 5), date(2027, 7, 19), date(2027, 8, 11),
    date(2027, 9, 20), date(2027, 9, 23), date(2027, 10, 11), date(2027, 11, 3),
    date(2027, 11, 23),
}


def day_type(d: date) -> str:
    """'weekday'（平日ダイヤ）か 'holiday'（土日祝ダイヤ）を返します。"""
    if d in HOLIDAYS or d.weekday() >= 5:
        return "holiday"
    if (d.month, d.day) in {(8, 13), (8, 14), (8, 15)}:      # 盆期間は土曜ダイヤ
        return "holiday"
    if (d.month, d.day) in {(12, 30), (12, 31), (1, 2), (1, 3)}:  # 年末年始は日祝ダイヤ
        return "holiday"
    return "weekday"


def merged(stop: str, dtype: str):
    """2系統を時刻順に混ぜた一覧 [(時刻, 系統, 行き先), ...] を返します。"""
    rows = []
    for route, info in TIMETABLE[stop].items():
        for t in info[dtype]:
            rows.append((t, route, info["dest"]))
    return sorted(rows)


def upcoming(stop: str, now: datetime, dtype: str, count: int = 8):
    """now以降の発車を count 件返します。[(時刻, 系統, 行き先, あと何分), ...]"""
    result = []
    for t, route, dest in merged(stop, dtype):
        h, m = map(int, t.split(":"))
        dep = now.replace(hour=h, minute=m, second=0, microsecond=0)
        if dep >= now:
            result.append((t, route, dest, int((dep - now).total_seconds() // 60)))
            if len(result) >= count:
                break
    return result


def row_html(t, route, dest, minutes=None):
    color = ROUTE_COLORS[route]
    wait = f'<span style="margin-left:auto;font-weight:bold;">あと{minutes}分</span>' if minutes is not None else ""
    return (
        '<div style="display:flex;align-items:center;gap:10px;padding:7px 10px;'
        'border-bottom:1px solid #ddd;font-size:1.15rem;">'
        f'<span style="font-size:1.5rem;font-weight:bold;min-width:4.2em;">{t}</span>'
        f'<span style="background:{color};color:#fff;border-radius:6px;'
        f'padding:2px 10px;font-weight:bold;">{route}系統</span>'
        f'<span style="color:#555;font-size:0.95rem;">{dest}</span>{wait}</div>'
    )


def section(stop: str, title: str, now: datetime, dtype: str):
    st.markdown(f"### {title}")
    rows = upcoming(stop, now, dtype)
    if rows:
        st.markdown("".join(row_html(t, r, d, m) for t, r, d, m in rows),
                    unsafe_allow_html=True)
    else:
        tomorrow = now + timedelta(days=1)
        ttype = day_type(tomorrow.date())
        first = merged(stop, ttype)[:5]
        label = "平日" if ttype == "weekday" else "土日祝"
        st.markdown(f"本日の運行は終了しました。明日の始発から（{label}ダイヤ）：")
        st.markdown("".join(row_html(t, r, d) for t, r, d in first),
                    unsafe_allow_html=True)
    with st.expander("全時刻表を見る"):
        st.markdown("".join(row_html(t, r, d) for t, r, d in merged(stop, dtype)),
                    unsafe_allow_html=True)


def main():
    st.set_page_config(page_title="市バス16・36系統", page_icon="🚌", layout="centered")
    now = datetime.now(ZoneInfo("Asia/Tokyo"))
    auto = day_type(now.date())

    st.title("🚌 市バス 16・36系統")
    choice = st.radio("ダイヤ", ["自動", "平日", "土日祝"], horizontal=True,
                      label_visibility="collapsed")
    dtype = auto if choice == "自動" else ("weekday" if choice == "平日" else "holiday")
    label = "平日ダイヤ" if dtype == "weekday" else "土日祝ダイヤ"
    st.caption(f"{now:%m月%d日 %H:%M} 現在 ／ {label}で表示中"
               f"（16系統=青、36系統=橙）")

    section("nada", "灘区役所前 発 → 阪急六甲方面", now, dtype)
    section("hankyu", "阪急六甲 発 → 灘区役所前方面", now, dtype)

    st.caption("阪急六甲発の36系統はJR六甲道止まりと106系統を除いています。"
               "時刻表は神戸市交通局（2026年4月改正）によります。"
               "遅延は反映されません。")


if __name__ == "__main__":
    main()
