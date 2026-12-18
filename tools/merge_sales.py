"""
여러 엑셀 매출 파일 합치기 + 거래처·월별 요약
Merge many Excel sales files + summarize by client and month

쓰는 법 / Usage:
  python merge_sales.py <입력 폴더> [<결과 파일.xlsx>]
  - 폴더 안의 모든 .xlsx 를 읽어 한 시트로 합칩니다. (Reads every .xlsx in the folder)
  - 필요한 칸: 날짜, 거래처, 금액  (Required columns: 날짜, 거래처, 금액)
"""
import sys, pathlib, pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "합계_결과.xlsx")
    files = sorted(p for p in src.glob("*.xlsx") if not p.name.startswith("~$"))
    if not files:
        print(f"엑셀 파일이 없습니다 / No .xlsx files in: {src}"); sys.exit(1)
    frames, skipped = [], []
    for f in files:
        df = pd.read_excel(f)
        miss = {"날짜", "거래처", "금액"} - set(df.columns)
        if miss:
            skipped.append(f"{f.name} (없는 칸 / missing: {', '.join(sorted(miss))})"); continue
        df["원본 파일"] = f.name; frames.append(df)
    if not frames:
        print("쓸 수 있는 파일이 없습니다 / No usable files:\n  " + "\n  ".join(skipped)); sys.exit(1)
    all_ = pd.concat(frames, ignore_index=True)
    all_["날짜"] = pd.to_datetime(all_["날짜"], errors="coerce")
    all_["금액"] = pd.to_numeric(all_["금액"], errors="coerce")
    all_["거래처"] = all_["거래처"].astype("string").str.strip()
    # 날짜·금액을 못 읽었거나 거래처가 빈 줄은 '확인 필요' 시트로 따로 모음 / rows to check
    need = all_["날짜"].isna() | all_["금액"].isna() | all_["거래처"].isna() | (all_["거래처"] == "")
    check, ok = all_[need].copy(), all_[~need].copy()
    bad = int(need.sum())
    ok["월"] = ok["날짜"].dt.strftime("%Y-%m")
    pivot = ok.pivot_table(index="거래처", columns="월", values="금액", aggfunc="sum", fill_value=0)
    pivot["합계"] = pivot.sum(axis=1); pivot = pivot.sort_values("합계", ascending=False)
    pivot.loc["월 합계"] = pivot.sum()
    with pd.ExcelWriter(out, engine="openpyxl") as w:
        pivot.to_excel(w, sheet_name="거래처x월 요약")
        ok.sort_values("날짜").to_excel(w, sheet_name="합친 원본", index=False)
        if bad:
            check.to_excel(w, sheet_name="확인 필요", index=False)
        for ws in w.book.worksheets:
            for c in ws[1]:
                c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3B2D"); c.alignment = Alignment(horizontal="center")
            for i, col in enumerate(ws.columns, 1):
                ws.column_dimensions[get_column_letter(i)].width = max(10, min(28, max(len(str(c.value or "")) for c in col) * 1.6))
            for row in ws.iter_rows(min_row=2):
                for c in row:
                    if isinstance(c.value, (int, float)): c.number_format = "#,##0"
    src_total, sum_total = ok["금액"].sum(), pivot.loc["월 합계", "합계"]
    print(f"완료 / Done: 파일 {len(frames)}개 · 행 {len(all_)}개 → {out}")
    print(f"검산 / Check: 원본 합계 {src_total:,.0f} = 요약 합계 {sum_total:,.0f} → {'일치 OK' if abs(src_total - sum_total) < 1e-6 else '불일치 MISMATCH'}")
    if skipped: print("건너뜀 / Skipped:\n  " + "\n  ".join(skipped))
    if bad: print(f"확인 필요 {bad}행 — '확인 필요' 시트를 보세요(날짜·금액을 못 읽었거나 거래처가 빈 줄) / {bad} rows need checking")

if __name__ == "__main__":
    main()
