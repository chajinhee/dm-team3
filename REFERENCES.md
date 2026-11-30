# References (IEEE numbered)

[1] H.-K. Shin, W. Lee, S. Choi, J.-H. Yun, and B.-G. Min, “HAI security datasets,” 2023. [Online]. Available: https://github.com/icsdataset/hai . HAI 23.05, source commit 2a814cebc9a66b06c9e5cd545e2d72e65d383737, accessed Nov. 16, 2026.

[2] H.-K. Shin, W. Lee, J.-H. Yun, and H. Kim, “HAI 1.0: HIL-based Augmented ICS Security Dataset,” in CSET, 2020. [Online]. Available: https://www.usenix.org/conference/cset20/presentation/shin . 초기 버전의 테스트베드 배경 설명에만 사용하며 이번 실험은 HAI 23.05임.

[3] J. Leskovec, A. Rajaraman, and J. D. Ullman, *Mining of Massive Datasets*, 3rd ed. Cambridge University Press, 2020. Publisher: https://www.cambridge.org/core/books/mining-of-massive-datasets/9CFE54DDEC0DA5F9558597816E5848C3 . Ch. 3 (MinHash/LSH), Ch. 6 (Apriori/PCY), Ch. 7 (K-means), Ch. 11 (dimensionality reduction). 방법론 배경 문헌이지 수업 슬라이드 충족 증명은 아님.

[4] NumPy Developers, “NumPy documentation.” [Online]. Available: https://numpy.org/doc/ . Used NumPy 2.5.5 (`requirements.txt`): arrays, covariance, eigenvalue decomposition, distance operations, seeded random generation.

[5] pandas Development Team, “pandas documentation.” [Online]. Available: https://pandas.pydata.org/docs/ . Used pandas 3.1.1 (`requirements.txt`): CSV, timestamps and tabulation.

[6] Matplotlib Development Team, “Matplotlib documentation.” [Online]. Available: https://matplotlib.org/stable/ . Used Matplotlib 3.11.2 (`requirements.txt`): result figures.

[7] 아주대학교 SCE331, 「Data Mining 팀 프로젝트: 프로젝트 안내 및 평가 rubric」, 수업 제공 문서, 사용자 첨부 SCE331_Project_Guidelines_Kor.pdf, 확인일 2026-11-16.

[8] Python Software Foundation, “Requests documentation.” [Online]. Available: https://requests.readthedocs.io/ . Used requests 2.x (`requirements.txt`, `>=2.31,<3`): downloading the HAI files in the detection fetch stage.

기획안의 최신 뉴스 사례는 원보도·공식 발표까지 별도로 검증하지 않았으므로 보고서 사실 근거로 인용하지 않았다. 외부 알고리즘 저장소의 소스 코드를 복사하지 않았으며, 라이브러리 호출과 교재의 알고리즘 원리에 기반한 프로젝트용 Python 구현이다. 라이브러리 버전은 Python 3.14.4 환경에서 전체 재현을 확인한 값이다 (`requirements.txt`). 초기 보고서 초안 생성에 쓰던 python-docx, ReportLab, koreanize-matplotlib 는 저장소에서 제거했다.
