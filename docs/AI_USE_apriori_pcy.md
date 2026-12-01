# AI 사용 기록: Apriori / PCY 파트 (보안A)

보고서 AI-use disclosure 작성용 원자료. 작업할 때마다 한 줄씩 추가한다.

- 도구: Claude Code (Anthropic), 모델 Claude Opus 5.5 (`claude-opus-5-5`)
- 원칙: 알고리즘 함수 본문은 본인이 작성. AI는 개념 설명, 함수 뼈대(서명·docstring), 테스트 작성, 코드 리뷰만 담당.

| 날짜 | AI가 한 일 | 영향받은 파일 | 본인이 검증·수정한 내용 |
|---|---|---|---|
| 2026-11-25 | 과제 안내문·팀 기획안·팀원 구현 분석, 개선 방향 제안 | (없음) | |
| 2026-11-25 | Apriori 함수 뼈대(서명·docstring·TODO) 작성 | `patterns/apriori.py` (본문은 본인 작성) | |
| 2026-11-25 | Apriori 테스트 작성 (교과서 예제, brute-force 대조) | `tests/test_apriori.py` | 교과서 예제 정답을 손으로 검산: [x] |
| 2026-11-25 | 함수별 빈칸 채우기 힌트 제공. `count_singletons`·`generate_candidates`·`count_candidates`는 본인이 빈칸을 채우고 AI가 버그 위치를 지적(import 누락, prune 부분집합 크기). `apriori` 본문의 while 루프 빈칸 3곳(함수 호출 인자, `k = k + 1`)은 AI가 답을 알려줌 | `patterns/apriori.py` | 테스트 8개 실행으로 확인 |
| 2026-11-25 | 본인 요청으로 코드 주석 추가 (코드 동작 변경 없음), 파일 상단 작성자 표기 수정 | `patterns/apriori.py` | 주석 추가 후 테스트 8개 재통과. 주석 내용 직접 읽고 확인: [x] |
| 2026-11-25 | 연관 규칙 생성: 뼈대(서명·docstring·공식)에 더해 본인 요청으로 **함수 본문 3개와 주석 전체를 AI가 작성** | `patterns/rules.py` | 테스트 9개 통과. 코드·주석 직접 읽고 이해 확인: [x] |
| 2026-11-25 | 규칙 생성 테스트 작성 (교과서 예제 수치, brute-force 대조) | `tests/test_rules.py` | 예제 confidence·lift 손 계산 검산: [x] |
| 2026-11-25 | PCY: 뼈대(서명·docstring)·`pair_hash`에 더해 본인 요청으로 **함수 본문 4개와 주석 전체를 AI가 작성** | `patterns/pcy.py` | 테스트 9개 통과 (Apriori 결과와 동일). 코드·주석 직접 읽고 이해 확인: [x] |
| 2026-11-25 | HAI 23.05 다운로드 실행·SHA-256 대조, 데이터 확보 기록 문서 작성 | `docs/DATA_HAI.md`, `requirements.txt` | 해시가 팀원 기록과 일치함을 확인 |
| 2026-11-25 | 본인 요청으로 **실험 코드 전체를 AI가 작성**: 거래 변환 모듈·단위 테스트, 실험 스크립트(E0 거래 통계, E1 공격 규칙 선택·검증, E2 PCY 대 Apriori, E3 민감도) | `patterns/transactions.py`, `tests/test_transactions.py`, `experiments/run_patterns.py` | 단위 테스트 6개 통과. 실험 설계(데이터 분할·지표)와 코드 직접 검토: [x] |
| 2026-11-25 | 개발 단계 1차 결과 해석(lift 순 선택의 과적합, PCY 메모리 조건) 및 개선 방향 제안 | (없음) | 결과 CSV 와 해석이 일치하는지 직접 확인: [x] |
| 2026-11-26 | 본인 요청으로 규칙 선택 기준 2개(coverage, novel) 추가 구현. test2 는 보지 않은 상태에서 test1 결과만 근거로 변경 | `experiments/run_patterns.py` | |
| 2026-11-26 | 세 기준 개발 단계 비교 해석. **test2 실행 전 주 기준을 coverage 로 결정**(본인 승인), 코드에 `PRIMARY_STRATEGY` 로 기록 | `experiments/run_patterns.py` | |
| 2026-11-26 | test2 최종 평가 1회 실행 (설정·기준 사전 고정) | `results/patterns/*final*` | |
| 2026-11-27 | 본인 요청으로 그림 4개 생성 코드 작성·실행, 레이아웃 확인 후 수정 | `experiments/make_figures.py`, `results/patterns/figures/` | 그림 수치와 CSV 대조: [x] |
| 2026-11-27 | 본인 요청으로 보고서 보안A 파트 초안 작성 (방법·실험 설계·결과·한계·AI 공개 문장). 참고문헌 [8][9] 는 AI 제안 | `docs/report_securityA_draft.md` | AI가 초안 수치를 CSV와 재대조해 3곳 수정. 본인 검토·수정: [x], 참고문헌 원문 확인: [x] |
| 2026-11-27 | 본인 요청으로 README 작성 (보안A 파트 실행 방법, 팀 파트는 빈칸) | `README.md` | README 의 테스트 명령 실행 확인 |
| 2026-11-27 | 팀원 새 패키지와 내 구현 비교, 강의자료 DM_03 과 두 구현 대조 | (없음) | 강의 쪽 번호를 직접 확인: [x] |
| 2026-11-27 | 본인 요청으로 강의 정의 반영: Interest 지표 추가, 강의 예제 테스트 6개 추가, 실험 결과에 Interest·규칙 지지도 열 추가, 보고서 초안·README 갱신. 선택 동작은 바꾸지 않음 (test2 실행 후 변경이므로 보고서에 명시) | `patterns/rules.py`, `tests/test_rules.py`, `tests/test_apriori.py`, `experiments/run_patterns.py`, `results/patterns/`, `docs/report_securityA_draft.md`, `README.md` | 테스트 38개 통과. 재실행 결과의 기존 열이 이전과 같음을 확인 (시간 열 제외) |
| 2026-11-27 | 본인 요청으로 팀 코드 정리 가이드와 결과 비교 스크립트 작성. 스크립트는 팀원 run.py 두 실행 결과(14개 파일 동일)와 인위적 차이로 동작 확인 | `docs/REFACTOR_GUIDE.md`, `tools/compare_results.py` | 가이드 내용 검토: [x] |
| 2026-11-27 | 본인 요청으로 정리 가이드 5절을 역할별 작업 순서로 수정 (PR #1 merge → 원본 업로드 → main 에서 파트별 브랜치, git 미사용 시 zip 경로) | `docs/REFACTOR_GUIDE.md` | |
| 2026-11-27 | 본인 요청으로 PR #1 merge, 팀원 원본 HAI_Project 업로드(수정 없음), 공통 모듈 common/ 작성(팀원 run.py 에서 설정·데이터 검사·정규화·60초 창 분리, 주석), run.py 가 common/ 을 쓰도록 변경, test_common 7개 작성 | `common/`, `HAI_Project/run.py`, `tests/test_common.py` | 원본 run.py 결과와 비교해 14개 파일 동일 (실행 시간 제외), 원본 test_pipeline 9개 통과 |
| 2026-11-28 | 본인 요청으로 PR #4·#5 리뷰(코드 대조, 테스트·결과 재현, 강의자료 DM_05·DM_06 대조), 리뷰 문구 초안 작성 | (없음, 리뷰 댓글은 본인이 게시) | 재현 결과는 직접 실행으로 확인 |
| 2026-11-28 | 본인 요청으로 common/data.py 에 파일별 로더 load_split 추가, load_and_check 는 같은 검사 함수를 쓰도록 정리, 해시 기록을 common/config.py 로, 테스트 5개 추가 | `common/data.py`, `common/config.py`, `tests/test_common.py`, `docs/REFACTOR_GUIDE.md` | 원본 run.py 결과 14개 파일 동일, 실제 데이터 해시 대조 통과. train2·train4 해시는 PR #4 값이며 직접 대조하지 않음 |
| 2026-11-29 | 본인 요청으로 통합 정리: requirements 통합, HAI_Project/ 정리(탐지 v1 부분만 experiments/run_detection_v1.py·tests/test_detection_v1.py 로 이동, 중복인 패턴·검색 코드와 옛 결과 삭제, 보고서 초안은 report/draft_v1/ 로, 원본 AI 기록은 docs/ 로), README 팀 전체 기준으로 재작성, 관련 문서 경로 수정 | `requirements.txt`, `experiments/run_detection_v1.py`, `tests/test_detection_v1.py`, `results/detection_v1/`, `experiments/make_figures_detection.py`, `report/draft_v1/`, `README.md`, `docs/` | 원본 run.py 결과와 탐지 결과 11개 파일 동일 확인. README 검토: [x] |
| 2026-11-29 | 통합 재현 확인 중 발견한 문제 수정: PR #6 이 탐지 v6 동결 대상인 common/config.py 를 바꿔 final 단계가 멈추던 것을, 해시 표를 common/hashes.py 로 분리하고 config.py 를 동결 당시 내용으로 되돌려 해결 | `common/config.py`, `common/hashes.py`, `common/data.py`, `tests/test_common.py` | 새로 clone 한 폴더에서 테스트 65개, 탐지 v1·v6 개발, 패턴 dev·final, 검색 재실행 후 커밋된 결과와 비교해 모두 같음 (실행 시간 제외). 탐지 v6 final 은 train2·train4 가 없어 미실행 |
| 2026-11-30 | 본인 요청으로 PR #7 과 main 충돌 해결(보안B AI 문장을 README AI 표에 반영, 옛 보고서 삭제 수용), 팀 합의 문서 삭제(PR_detection, REFACTOR_GUIDE, DATA_HAI, 제출 체크리스트, 옛 보고서 초안 폴더), REFERENCES.md 를 최상위로 이동, 끊긴 링크 수정 | `README.md`, `REFERENCES.md`, `docs/`, `common/hashes.py`, `common/__init__.py`, `tools/compare_results.py` | 테스트 65개 통과 |
| 2026-11-30 | 본인 요청으로 REFERENCES.md 라이브러리 버전을 requirements.txt 값으로 수정, requests 항목 추가, 삭제된 파일 언급 정리. 최종 제출 전 코드 점검(새 clone 에서 테스트·그림 재생성) | `REFERENCES.md` | 테스트 65개 통과, 패턴 그림 바이트 동일 재생성 |
| 2026-11-25 | PCY 테스트 작성 (Apriori 결과와 동일성, 후보 수 감소 확인) | `tests/test_pcy.py` | |
