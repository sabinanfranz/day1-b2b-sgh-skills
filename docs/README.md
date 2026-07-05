# 온보딩 · 학습 자료

`development-harness`와 `validated-plan` 계열 스킬을 **처음 접하는 팀원**을 위한 학습 자료다.
스킬을 설치하기 전에 "이게 뭘 하는 도구이고, 언제 쓰는가"를 먼저 이해하는 용도.

집 수리·인테리어 공사 비유로 일관되게 설명한다 — 난이도 sizing = 공사 규모 판단, 하네스 레벨 = 공사 방식, 검증/검수 분리 = 시공 확인/준공 검사.

## 자료 목록

| 파일 | 형식 | 내용 |
|---|---|---|
| [development-harness-정리.md](development-harness-정리.md) | Markdown (원본) | development-harness 전체 개념 정리 — R1~R6 sizing, Level 0~3 하네스, 검증/검수/evidence/alignment/핸드오프 |
| [development-harness-정리.html](development-harness-정리.html) | Standalone HTML | 위 md의 시각 학습본 — 용어집·검색·다크모드·FAQ·자가진단 등 인터랙션 포함. 브라우저로 바로 열면 된다 |
| [validated-plan-정리.html](validated-plan-정리.html) | Standalone HTML | `validated-plan` 스킬 소개·학습본 — Clarify → Plan v1 → Validation v1 → 메타 검증 → v2 → 실행 → Gap 보완 루프 |
| [PHILOSOPHY.md](PHILOSOPHY.md) | Markdown (원본) | 이 스킬을 **왜** 이렇게 만들었나 — 다섯 가지 설계 믿음 + 재귀적·모듈적 작업 구조 |
| [PHILOSOPHY.html](PHILOSOPHY.html) | Standalone HTML | 위 md의 시각 학습본 — 5부품 반복·크기별 조립·재귀 구조 시각화 포함 |

## 읽는 순서 (추천)

1. **무엇을 하나** — `development-harness-정리.html`을 브라우저로 훑는다 (외부 의존성 없는 standalone이라 더블클릭이면 열림).
2. **어떻게 도나** — 큰 작업을 실제로 굴릴 땐 `validated-plan-정리.html`을 본다 (하네스 Level 3의 실행 커널).
3. **왜 이렇게 깐깐한가** — `PHILOSOPHY.html`. 규칙보다 이 한 장이 도구의 결을 더 빨리 전한다.

## 원문 vs 요약

- **정확한 원문**: `-정리.md` / `PHILOSOPHY.md`가 사람이 읽는 원본. HTML은 여기서 파생됐다.
- **스킬 자체 규칙(SSOT)**: 학습 자료는 요약본이다. 강제되는 전체 규칙은 [`skills/development-harness/`](../skills/development-harness/)의 `SKILL.md` + `references/`가 정본이다.

> 이 자료들은 소개·온보딩용 **요약**이다. 메타/검증 항목 등 일부 표는 의도적으로 축약돼 있으니, 실제 적용 기준은 스킬 정본을 따를 것.
