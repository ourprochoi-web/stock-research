#!/usr/bin/env python3
"""collect.py 회귀 테스트 (2026-10-21) — 거짓 404 재시도·제자리 교체·자정 넘김 수집일.
2026-12-12 추가: 순살 최근 7영업일 자동 백필·주말 스킵·ok+파일 스킵·09:00 KST 전 오늘 제외·check_intake 누락 경고.
네트워크 없이 돈다: fetch 를 가짜로 바꾸고 LOG/FILES 를 임시 폴더로 돌린다.
용법: python3 intake/test_collect.py
"""
import io, json, os, sys, tempfile
from datetime import datetime, date
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import collect as C  # noqa: E402

DAY = "2026-10-20"


def setup(rows):
    tmp = tempfile.mkdtemp()
    C.LOG = os.path.join(tmp, "collected.jsonl"); C.FILES = os.path.join(tmp, "files")
    io.open(C.LOG, "w", encoding="utf-8").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    return tmp


def rows():
    return [json.loads(l) for l in io.open(C.LOG, encoding="utf-8") if l.strip()]


def test_stale_404_retried_in_place():
    other = {"id": "c-20261020-t01", "date": DAY, "kind": "telegram", "host": "t.me", "status": "ok"}
    stale = {"id": "c-20261020-01", "date": DAY, "kind": "뉴스레터", "host": "soonsal.com", "status": "404", "file": None, "routed": False, "note": "HTTP 404"}
    tail = {"id": "c-20261020-t02", "date": DAY, "kind": "telegram", "host": "t.me", "status": "ok"}
    setup([other, stale, tail])
    calls = []
    def fake(url, timeout=25):
        calls.append(url)
        return (200, b"<html>soonsal 1020</html>") if "soonsal" in url else (200, b"tsmc page")
    C.fetch = fake
    C.main(["collect.py", "--date", DAY, "--no-macro", "--no-backfill"])
    R = rows()
    assert any("soonsal" in u for u in calls), "404 행이 재시도되지 않음"
    assert [r["id"] for r in R][:3] == ["c-20261020-t01", "c-20261020-01", "c-20261020-t02"], "제자리 교체 아님"
    s = R[1]
    assert s["status"] == "ok" and s["file"] == "intake/files/soonsal/2026/1020.html" and s["retry_of"] == "404", s
    assert sum(1 for r in R if r["host"] == "soonsal.com") == 1, "soonsal 줄이 늘었음"
    assert os.path.exists(os.path.join(C.FILES, "soonsal/2026/1020.html"))
    print("ok  stale 404 → 재시도·같은 id 제자리 교체(줄 수 그대로)")


def test_still_failing_replaced_not_appended():
    stale = {"id": "c-20261020-01", "date": DAY, "kind": "뉴스레터", "host": "soonsal.com", "status": "404", "file": None, "routed": False, "note": "HTTP 404"}
    setup([stale])
    C.fetch = lambda url, timeout=25: (404, b"") if "soonsal" in url else (403, b"")
    C.main(["collect.py", "--date", DAY, "--no-macro", "--no-backfill"])
    R = rows()
    assert [r["id"] for r in R if r["host"] == "soonsal.com"] == ["c-20261020-01"], R
    assert R[0]["status"] == "404" and R[0]["retry_of"] == "404"
    print("ok  또 404 → 줄 추가 없이 같은 id 갱신")


def test_ok_row_skipped():
    okrow = {"id": "c-20261020-01", "date": DAY, "kind": "뉴스레터", "host": "soonsal.com", "status": "ok", "file": "intake/files/soonsal/2026/1020.html", "sha256": "x"}
    tmp = setup([okrow])
    put_file(tmp, date(2026, 10, 20))  # 2026-12-12: ok 행은 파일까지 있어야 건너뛴다
    hit = []
    C.fetch = lambda url, timeout=25: (hit.append(url), (403, b""))[1]
    C.main(["collect.py", "--date", DAY, "--no-macro", "--no-backfill"])
    assert not any("soonsal" in u for u in hit), "ok 행을 다시 받음"
    assert rows()[0] == okrow
    print("ok  ok 행은 건너뜀")


def test_collection_day():
    os.environ.pop("COLLECT_DATE", None)
    kst = C.KST
    assert str(C.collection_day([], datetime(2026, 10, 20, 0, 7, tzinfo=kst))) == "2026-10-19"
    assert str(C.collection_day([], datetime(2026, 10, 20, 16, 30, tzinfo=kst))) == "2026-10-20"
    os.environ["COLLECT_DATE"] = "2026-10-19"
    assert str(C.collection_day([], datetime(2026, 10, 20, 9, 0, tzinfo=kst))) == "2026-10-19"
    assert str(C.collection_day(["--date", "2026-10-18"])) == "2026-10-18"
    os.environ.pop("COLLECT_DATE")
    print("ok  수집일: --date > COLLECT_DATE > 06:00 KST 전이면 전날")


# ── 2026-12-12 순살 백필 ────────────────────────────────────────────────

SS = "soonsal.com"


def ss_row(d, status="ok", rid=None, with_file=True, **kw):
    ds = d.strftime("%Y-%m-%d")
    r = {"id": rid or f"c-{d:%Y%m%d}-01", "date": ds, "kind": "뉴스레터", "host": SS, "path": f"/newsletters/{d:%Y}/{d:%m%d}.html",
         "status": status, "file": f"intake/files/soonsal/{d:%Y}/{d:%m%d}.html" if status == "ok" else None, "routed": status == "ok", "auto": True}
    r.update(kw)
    return r


def put_file(tmp, d):
    path = os.path.join(C.FILES, f"soonsal/{d:%Y}/{d:%m%d}.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    io.open(path, "w").write("<html>old</html>")


def test_recent_business_days_skip_weekends():
    got = C.recent_business_days(date(2026, 12, 14))  # 월요일
    assert [d.isoformat() for d in got] == ["2026-12-03", "2026-12-04", "2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11", "2026-12-14"][-7:], got
    assert all(d.weekday() < 5 for d in got) and len(got) == 7
    sat = C.recent_business_days(date(2026, 12, 12))  # 토요일 — 앵커가 주말이면 금요일부터
    assert sat[-1] == date(2026, 12, 11) and len(sat) == 7
    print("ok  최근 7영업일 — 주말 제외")


def test_backfill_missing_days_and_inplace_404():
    anchor = date(2026, 12, 11)  # 금
    days = C.recent_business_days(anchor)  # 12/3 12/4 12/7 12/8 12/9 12/10 12/11
    # 12/7·12/8 ok+파일 · 12/9 행 없음(누락) · 12/10 404 행 · 12/11 ok 행인데 파일 없음 · 12/3 12/4 행 없음
    tmp = setup([ss_row(date(2026, 12, 7)), ss_row(date(2026, 12, 8)),
                 ss_row(date(2026, 12, 10), "404", note="HTTP 404"),
                 ss_row(date(2026, 12, 11), routed=True)])
    put_file(tmp, date(2026, 12, 7)); put_file(tmp, date(2026, 12, 8))
    calls = []
    def fake(url, timeout=25):
        calls.append(url)
        return (200, b"<html>soonsal</html>") if "soonsal" in url else (403, b"")
    C.fetch = fake
    C.main(["collect.py", "--date", str(anchor), "--no-macro"])
    soon = [u for u in calls if "soonsal" in u]
    want = {f"https://soonsal.com/newsletters/2026/{m}.html" for m in ("1203", "1204", "1209", "1210", "1211")}
    assert set(soon) == want and len(soon) == 5, soon  # ok+파일(12/7·12/8)은 네트워크 요청 없음
    R = [r for r in rows() if r["host"] == SS]
    by = {r["date"]: r for r in R}
    assert len(R) == 7, f"줄 수 {len(R)}"  # 신규 12/3 12/4 12/9 만 추가
    assert by["2026-12-10"]["id"] == "c-20261210-01" and by["2026-12-10"]["status"] == "ok" and by["2026-12-10"]["retry_of"] == "404"
    assert by["2026-12-09"]["id"] == "c-20261209-01" and "retry_of" not in by["2026-12-09"]
    assert by["2026-12-11"]["id"] == "c-20261211-01" and by["2026-12-11"]["routed"] is True, by["2026-12-11"]  # ok 인데 파일 없던 행 — 라우팅 표시 유지
    assert [r["id"] for r in rows() if r["host"] == SS][:3] == ["c-20261207-01", "c-20261208-01", "c-20261210-01"], "제자리 교체 아님"
    for m in ("1203", "1204", "1209", "1210", "1211"):
        assert os.path.exists(os.path.join(C.FILES, f"soonsal/2026/{m}.html")), m
    print("ok  누락 날짜 백필 · 404 제자리 교체(retry_of) · ok+파일 스킵")


def test_all_present_no_network_and_weekend_skipped():
    anchor = date(2026, 12, 12)  # 토요일 — 주말은 시도하지 않는다
    days = C.recent_business_days(anchor)
    tmp = setup([ss_row(d) for d in days])
    for d in days:
        put_file(tmp, d)
    hit = []
    C.fetch = lambda url, timeout=25: (hit.append(url), (403, b""))[1]
    C.main(["collect.py", "--date", str(anchor), "--no-macro"])
    assert not [u for u in hit if "soonsal" in u], hit
    assert not any("1212" in u for u in hit), "토요일을 시도함"
    assert len([r for r in rows() if r["host"] == SS]) == 7
    print("ok  전부 ok+파일이면 순살 요청 0건 · 주말 스킵")


def test_failed_refetch_keeps_ok_row():
    d = date(2026, 12, 8)
    setup([ss_row(d)])  # ok 행인데 파일 없음 → 다시 받다가 404 가 나도 ok 행을 덮지 않는다
    C.fetch = lambda url, timeout=25: (404, b"")
    C.main(["collect.py", "--date", str(d), "--no-macro", "--no-backfill"])
    r = [x for x in rows() if x["host"] == SS]
    assert len(r) == 1 and r[0]["status"] == "ok", r
    print("ok  파일 없는 ok 행 재시도가 실패해도 ok 행 유지")


def test_before_publish_today_excluded():
    kst = C.KST
    anchor = date(2026, 12, 10)
    early = C.soonsal_days(anchor, now=datetime(2026, 12, 10, 7, 40, tzinfo=kst))
    assert anchor not in early and early[-1] == date(2026, 12, 9), early
    late = C.soonsal_days(anchor, now=datetime(2026, 12, 10, 10, 20, tzinfo=kst))
    assert late[-1] == anchor
    assert C.soonsal_days(date(2026, 12, 12), now=datetime(2026, 12, 12, 9, 42, tzinfo=kst))[-1] == date(2026, 12, 11)
    assert C.soonsal_days(anchor, now=datetime(2026, 12, 10, 7, 40, tzinfo=kst), backfill=False) == []
    print("ok  09:00 KST 전 오늘 제외(거짓 404 방지) · --no-backfill 은 하루치")


def test_soonsal_only_skips_tsmc_and_macro():
    anchor = date(2026, 12, 11)
    days = C.recent_business_days(anchor)
    tmp = setup([ss_row(d) for d in days])
    for d in days:
        put_file(tmp, d)
    hit = []
    C.fetch = lambda url, timeout=25: (hit.append(url), (403, b""))[1]
    C.main(["collect.py", "--date", str(anchor), "--soonsal-only"])
    assert hit == [], hit
    assert not [r for r in rows() if r["kind"] in ("월지표", "매크로")]
    print("ok  --soonsal-only 는 TSMC·매크로를 건드리지 않음")


def test_check_intake_gap_warning():
    import importlib.util
    spec = importlib.util.spec_from_file_location("check_intake", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".githooks", "check_intake.py"))
    CI = importlib.util.module_from_spec(spec); spec.loader.exec_module(CI)
    kst = C.KST
    days = C.recent_business_days(date(2026, 12, 11))
    rows_ = [ss_row(d) for d in days if d not in (date(2026, 12, 9), date(2026, 12, 10))]
    rows_.append(ss_row(date(2026, 12, 10), "404", note="HTTP 404"))
    # 12/12(토) 10:00 — 9:30 이후라 오늘 포함이지만 주말이라 영향 없음. 12/9·12/10 만 누락
    assert CI.soonsal_gaps(datetime(2026, 12, 12, 10, 0, tzinfo=kst), rows_, lambda f: True) == ["2026-12-09", "2026-12-10"]
    # 파일이 없으면 ok 행이어도 누락
    assert CI.soonsal_gaps(datetime(2026, 12, 12, 10, 0, tzinfo=kst), rows_, lambda f: "1208" not in f)[:1] == ["2026-12-08"]
    # 월요일 09:10 — 오늘(월)은 아직 안 센다(09:30 전) · 09:40 이면 센다
    mon_rows = [ss_row(d) for d in C.recent_business_days(date(2026, 12, 11))]
    assert CI.soonsal_gaps(datetime(2026, 12, 14, 9, 10, tzinfo=kst), mon_rows, lambda f: True) == []
    assert CI.soonsal_gaps(datetime(2026, 12, 14, 9, 40, tzinfo=kst), mon_rows, lambda f: True) == ["2026-12-14"]
    print("ok  check_intake 누락 경고(최근 7영업일 · 09:30 KST 기준)")


if __name__ == "__main__":
    test_stale_404_retried_in_place()
    test_still_failing_replaced_not_appended()
    test_ok_row_skipped()
    test_collection_day()
    test_recent_business_days_skip_weekends()
    test_backfill_missing_days_and_inplace_404()
    test_all_present_no_network_and_weekend_skipped()
    test_failed_refetch_keeps_ok_row()
    test_before_publish_today_excluded()
    test_soonsal_only_skips_tsmc_and_macro()
    test_check_intake_gap_warning()
    print("all ok")
