# AI-use disclosure

- 서비스 / 제공자: BAZE Mindlogic Super Agent / 마인드로직(MindLogic).
- 모델·버전: CLaude Opus 5.5, GPT-6.2 Astra
- 사용 시점: 2026-11-16 ~ 2026-11-29
- 도움받은 작업: 공식 데이터 확보, 데이터 검증·전처리 설계, Python 실험 코드 작성·실행, 6개 알고리즘 구현, 표·그림 생성, README초안 작성.
- 영향 범위: run.py, figures.py, test_pipeline.py, build_report.py, results/, figures/, reports/, README.md 전반.
- 현재 수행한 검증: 원제공자 저장소 확인; 고정 commit 원자료 5개 SHA-256 기록; 센서 열 수·결측·시각 연속성·레이블 대응 검사; Apriori/PCY 출력 동일성 assert; 소규모 합성 입력 9개 단위 테스트 통과; 실제 train1/test1/test2 실험 실행(대조군 생성).

