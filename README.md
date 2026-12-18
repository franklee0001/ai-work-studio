# AI 업무 작업실 · AI Work Studio

개발팀 없는 회사를 위한 업무 자동화 이야기와 무료 도구.
Business automation notes and free tools for companies with no dev team.

## 무료 도구 · Free tool — `tools/merge_sales.py`

폴더 안의 엑셀 매출 파일을 모두 합치고 거래처×월 요약표를 만듭니다.
Merges every Excel sales file in a folder and builds a client × month summary.

```bash
pip install pandas openpyxl
python tools/merge_sales.py 매출폴더 결과.xlsx
```

- 필요한 칸 / Required columns: `날짜`(date), `거래처`(client), `금액`(amount)
- 칸이 빠진 파일은 건너뛰고 이유를 알려 줌 / Files missing columns are skipped with a reason
- 날짜를 못 읽은 행 수 표시 / Unreadable dates are counted

MIT License. 이 저장소의 글·도구는 AI 도구로 만들고 실제 실행으로 확인했습니다. / Made with AI tools and verified by running.

사이트 / Site: https://franklee0001.github.io/ai-work-studio/
