# dm-team3: HAI 23.05 산업제어 시계열의 공격 이상 탐지와 패턴 분석

데이터마이닝(SCE331) 3조 팀 프로젝트 저장소입니다.

## Overview

산업제어 시스템 테스트베드의 센서·제어 신호(HAI 23.05)만으로, 네트워크 로그 없이 공격을 발견하고 설명할 수 있는지 분석합니다. 세 파트는 목적이 달라 하나의 점수로 순위를 매기지 않습니다.

| 파트 | 강의 알고리즘 | 질문 | 담당 |
|---|---|---|---|
| 이상 탐지 | PCA (재구성오차), K-means | 정상 운전에서 벗어난 시점을 찾을 수 있는가 | 엄지혜 |
| 패턴 해석 | Apriori, 연관 규칙, PCY | 공격 창과 함께 나타나는 센서 상태 조합은 무엇인가 | 차진희 |
| 사례 검색 | MinHash, LSH | 비슷한 과거 운전 창을 빠르게 찾을 수 있는가 | 최지혜 |

## Team

| 이름 | 담당 |
|---|---|
| 엄지혜 | 이상 탐지 (PCA, K-means) |
| 차진희 | 패턴 해석 (Apriori, 연관 규칙, PCY), 저장소 관리·통합 |
| 최지혜 | 사례 검색 (MinHash, LSH) |

## Repository layout

```
common/                      팀 공통: 설정·해시(config), 데이터 확보·검증(data), 정규화(preprocess), 60초 창(windows)
detection/                   이상 탐지: PCA, K-means(k-means++), 시차 잔차, 후처리, 평가 지표
patterns/                    패턴 해석: Apriori, 연관 규칙, PCY, 센서 → 거래 변환
retrieval/                   사례 검색: MinHash 서명, LSH 색인, 검색
experiments/
  run_detection_v1.py        탐지 v1: 강의식 PCA·K-means·Z-score (test2 사전 고정 평가)
  run_detection.py           탐지 v6: 시차 잔차·K-means 후속 비교 (fetch / develop / final)
  make_figures_detection.py  탐지 그림
  run_patterns.py            패턴 실험 E0~E3 (dev / final)
  make_figures.py            패턴 그림
  run_retrieval.py           검색 실험
tests/                       단위 테스트 65개 (작은 합성 입력·강의 예제, 실제 데이터 아님)
results/
  detection_v1/              탐지 v1 결과
  detection/                 탐지 v6 결과·그림
  patterns/                  패턴 결과·그림
  retrieval/                 검색 결과
tools/                       결과 비교 도구 (실행 시간 열 제외)
docs/                        데이터 기록, 파트별 설명·AI 사용 기록, 보고서 초안
report/draft_v1/             팀 원본 보고서 초안 (참고용, 옛 수치 포함)
data/                        원본 데이터 (저장소에 포함하지 않음, .gitignore)
```

**직접 작성한 코드와 외부 코드의 구분.** 모든 알고리즘은 프로젝트용으로 구현했으며 외부 저장소의 알고리즘 코드를 복사하지 않았습니다. 사용한 라이브러리는 NumPy, pandas, matplotlib, requests(다운로드)뿐입니다. 파일별 작성자와 AI 지원 여부는 각 파일 상단과 아래 AI-use statement 의 기록 파일에 있습니다.

## Data sources and acquisition

- 원제공자: H.-K. Shin, W. Lee, S. Choi, J.-H. Yun, B.-G. Min, *HAI security datasets*. https://github.com/icsdataset/hai
- 버전: **HAI 23.05**, 원본 저장소 고정 commit `2a814cebc9a66b06c9e5cd545e2d72e65d383737`
- 사용 파일

| 파일 | 쓰는 파트 |
|---|---|
| `hai-train1.csv`, `hai-test1.csv`, `label-test1.csv` | 전체 |
| `hai-test2.csv`, `label-test2.csv` | 전체 (최종 평가·검색 질의) |
| `hai-train2.csv`, `hai-train4.csv` | 탐지 v6 만 |

- 원본은 재배포하지 않습니다. 파일별 SHA-256 은 `common/hashes.py` 와 [docs/DATA_HAI.md](docs/DATA_HAI.md) 에 있고, 코드가 읽을 때마다 대조합니다.
- `label-test2.csv` 는 timestamp 가 분 단위로만 기록되어 있어 timestamp 로 합칠 수 없습니다. 코드는 행 수, 분 단위 시각, 1초 연속성을 검사한 뒤 행 순서로 대응시킵니다 (`common/data.py`).

7개 파일 모두 받기 (약 600 MB, 해시 확인 포함):

```powershell
python -m experiments.run_detection --stage fetch
```

## Environment / setup

확인한 환경: Python 3.14.4, Windows 11. 라이브러리 버전은 `requirements.txt` 에 고정했습니다.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Reproducing the main results

모든 명령은 저장소 최상위 폴더에서 실행합니다. 실행 시간 값은 실행마다 달라지며, 그 외 값은 같게 나옵니다 (`tools/compare_results.py` 로 확인).

```powershell
# 0. 단위 테스트 (65개)
python -m unittest discover tests

# 1. 이상 탐지
python -m experiments.run_detection_v1 --data data --out results/detection_v1   # v1: 강의식 PCA·K-means
python -m experiments.run_detection --stage develop                              # v6: test1 로 설정 고정
python -m experiments.run_detection --stage final                                # v6: test2 후향 비교
python -m experiments.make_figures_detection

# 2. 패턴 해석
python -m experiments.run_patterns --stage dev      # test1 로 규칙 선택 기준 결정 (약 5분)
python -m experiments.run_patterns --stage final    # 고정한 규칙을 test2 에서 1회 평가
python -m experiments.make_figures

# 3. 사례 검색
python -m experiments.run_retrieval --data data --out results/retrieval
```

### 데이터 누출 방지

- 정규화·모델 적합은 train1 앞 60% 에서만 하고, 임계값은 train1 뒤 40% 로 보정합니다.
- 설정과 규칙 선택 기준은 test1(또는 그 앞·뒤 절반)에서 정하고, test2 는 최종 평가에 씁니다.
- 레이블은 탐지기 입력과 거래 생성에 쓰지 않습니다. 패턴 파트는 규칙 마이닝 단계에서만 `ATTACK` 항목으로 붙입니다.
- 탐지 v6 의 test2 결과는 v2~v6 실험 중 같은 test2 를 반복 확인한 **후향 비교**입니다. 사전 고정 평가는 v1 입니다 ([docs/DETECTION_README.md](docs/DETECTION_README.md)).

### 주요 결과 (test2, 공격 구간 38개)

| 파트 | 결과 | 출처 |
|---|---|---|
| 탐지 v1 PCA (`PCA-0.99`) | F1 0.423, 13/38 구간, 정상 1시간당 오경보 0.37회 | `results/detection_v1/detection_test2.csv` |
| 탐지 v1 K-means (`K-means-16`) | F1 0.338, 29/38 구간, 오경보 29.98회/h | 같은 파일 |
| 탐지 v6 시차 잔차 (후향) | F1 0.557, 21/38 구간, 오경보 0.68회/h | `results/detection/evaluation.csv` |
| 패턴 규칙 (coverage 기준) | 창 단위 F1 0.223 (항상 공격 baseline 0.083), 13/38 구간, 정상 1시간당 오경보 2.9창 | `results/patterns/e1_final_summary.csv` |
| PCY 대 Apriori | 24개 조건 모두 같은 빈발 쌍, 후보 5.9~74.1% 감소, 추정 메모리 이득은 1개 조건 | `results/patterns/e2_pcy.csv` |
| MinHash / LSH | 정확 Top-5 대비 Recall@5 0.641 / 0.432, LSH 평균 후보 22.6개 (갤러리 900, 질의 200) | `results/retrieval/summary.json` |

파트별 상세: [탐지](docs/DETECTION_README.md), [패턴](docs/report_securityA_draft.md), [검색](docs/SECURITY_B_VERIFY.md).

## References and external code

- 데이터: 위 HAI 원제공자.
- 알고리즘: SCE331 강의자료 (DM_03 빈발 항목집합, DM_05 군집, DM_06 차원 축소, MinHash·LSH), 파트별 참고문헌은 [docs/report_securityA_draft.md](docs/report_securityA_draft.md), [docs/DETECTION_README.md](docs/DETECTION_README.md), [report/draft_v1/REFERENCES.md](report/draft_v1/REFERENCES.md).
- 외부 알고리즘 코드는 사용하지 않았습니다.

## AI-use statement

| 대상 | 도구 | 기록 |
|---|---|---|
| 팀 원본 코드·보고서 초안 (`HAI_Project/`, 2026-11-16) | BAZE Mindlogic Super Agent | [docs/AI_USE_HAI_Project_original.md](docs/AI_USE_HAI_Project_original.md) |
| 이상 탐지 | OpenAI Codex | [docs/AI_USE_detection.md](docs/AI_USE_detection.md) |
| 패턴 해석, 공통 모듈, 통합 정리 | Anthropic Claude Code (claude-opus-5-5) | [docs/AI_USE_apriori_pcy.md](docs/AI_USE_apriori_pcy.md) |
| 사례 검색 | Claude Opus 5.5, GPT-6.2 Astra | 아래 문단, [docs/SECURITY_B_VERIFY.md](docs/SECURITY_B_VERIFY.md) |

보안B 파트는 Claude Opus 5.5와 GPT-6.2 Astra의 도움을 받았습니다 (2026-11-20~27). 60초 시간 창과 HIGH, LOW 항목 집합을 구성하는 방법을 정리하고, 정확 Jaccard·MinHash·LSH 검색 코드의 초안 작성에 AI를 사용했습니다. 원본 run.py를 확보하는 방법과 검색 결과 비교 절차는 [보안 B 검증 문서](docs/SECURITY_B_VERIFY.md)에 정리했습니다.

각 기록에 AI 가 한 일, 영향받은 파일, 사람이 검증한 내용을 적었습니다. 최종 제출 내용에 대한 책임은 팀에 있습니다.
