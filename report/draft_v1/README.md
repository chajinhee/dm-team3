# 옛 보고서 초안 (draft v1, 참고용)

팀 원본 `HAI_Project/` 에 있던 보고서 초안과 그림입니다. 통합 정리(2026-11-29)에서 옮겨 왔습니다.

- `reports/TeamXX_Report.*` : 2026-11-16 원본 실행 기준 초안 (PDF·DOCX·MD)
- `figures/` : 위 초안의 그림
- `REFERENCES.md`, `SUBMISSION_CHECKLIST.md` : 원본 참고문헌과 제출 체크리스트

**주의.** 이 초안의 패턴(Apriori/PCY)과 검색(MinHash/LSH) 수치는 옛 `run.py` 결과입니다. 최종 보고서는 현재 저장소의 `results/` 수치를 써야 합니다. 예를 들어 초안의 "PCY 가 Apriori 보다 느림"은 구현에 따라 바뀌는 실행 시간 비교라 최종 결론에 쓰지 않습니다 (`docs/report_securityA_draft.md` 참고).

초안을 만들던 `build_report.py`, `figures.py` 와 옛 결과 파일은 삭제한 옛 결과를 읽어야 해서 함께 지웠습니다. 필요하면 삭제 전 commit 에서 꺼낼 수 있습니다.

```powershell
git show 5fa0eae:HAI_Project/build_report.py > build_report.py
```

AI 사용 기록은 `docs/AI_USE_HAI_Project_original.md` 에 있습니다.
