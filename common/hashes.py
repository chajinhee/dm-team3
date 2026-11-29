"""HAI 23.05 고정 commit 파일의 SHA-256. common.data.load_split 이 읽을 때 대조한다.

작성: Claude Code (Anthropic, claude-opus-5-5), 2026-11-28. 본인 요청.
[통합 2026-11-29] 처음에는 common/config.py 에 넣었지만, config.py 는 탐지 v6 가
동결 검사하는 파일(experiments/run_detection.py 의 source_hashes)이라 내용이 바뀌면
`--stage final` 이 멈춘다. 그래서 이 파일로 분리하고 config.py 는 동결 당시 내용으로 되돌렸다.

앞의 5개: 보안A 가 2026-11-25 직접 받아 확인 (docs/DATA_HAI.md), 팀원 기록과도 일치.
train2·train4: PR #4 (detection/data_hashes.json) 의 값.
"""

HAI_SHA256 = {
    "hai-train1.csv": "53007b0ba604fbf338e7ac2e08cd81d874b5d1388f3aecb213ddcba5bf2bec4a",
    "hai-test1.csv": "78c7f1d4de1f2ab9ccc2f8c719f80f831033543adb0c81d0d78f84f40838d4be",
    "hai-test2.csv": "b2b8dd295aefd87e39260fe43cb4c73ee86d6264b0ac4b0761e7efb0c2b545c3",
    "label-test1.csv": "eaf69edb9c5834bc393afd7bf658b5e408d34fd7bfc3261f80516765fb818fbc",
    "label-test2.csv": "8090c44981176e39b0f01a7126a80248ac0b93355c00f9db4d4e2f2106452b92",
    "hai-train2.csv": "0e520e82bf78a661ab19ce4967f3c766bd809820f457a9c90c365102d4534c56",
    "hai-train4.csv": "56658c83657d42a65db982b864362e0d0ffeb96d1f7b357d5e76e3a5c522d940",
}
