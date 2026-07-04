---
name: learning-revise
description: learning-audit가 낸 진단 리포트를 받아 학습 산출물(교안·튜토리얼·온보딩 HTML/md)을 P0부터 수술적으로 보강하고, 다시 audit를 돌려 루프를 닫는 author 레인 스킬. 스스로 진단하지 않는다(진단은 learning-audit) — 항상 외부 audit 리포트를 입력으로 받아 author와 review를 분리한다. 처방 4종 세트(일상 비유→왜→현장 예시→mock이면 가짜 명시)와 토대 개념 spaced recall로 이해 부채를, 환경 온보딩·복구 단서로 마찰 P0를 메운다. 작동하는 부분은 보존하고 결손만 외과적으로 고친다. Use when 교안 진단 리포트를 바탕으로 약점을 보강·수정하거나 P0 이탈 지점을 메울 때. Trigger keywords "진단 결과 반영", "교안 보강", "약점 수정", "P0 메우기", "이해 부채 보강", "audit 결과 적용", "교안 개선". Do NOT use when 아직 진단이 없어 먼저 약점을 찾아야 하거나(→ learning-audit) 교안을 새로 생성할 때(→ html-coach).
---

> **번들 배치**: 이 플러그인의 다섯 스킬(html-coach·html-explain·html-core·learning-audit·learning-revise)은 형제 폴더로 함께 설치된다. 본문·참조 문서의 `html-core/...`·`learning-audit/...` 같은 스킬 경로 표기는 **이 스킬 폴더 기준 형제 디렉토리**(예: `../html-core/SKILL.md`)를 가리킨다.

# learning-revise — 진단 기반 수술적 보강 (author 레인)

## Purpose
`learning-audit` 리포트를 입력으로 받아 산출물을 고친다. **스스로 진단하지 않는다** — author(고침)와 review(찾음)는 별도 패스여야 한다(같은 컨텍스트에서 자기 승인 금지). audit가 없으면 먼저 audit를 부르거나 사용자에게 리포트를 요청한다.

## Workflow

**1. 입력 확정.** audit 리포트 + 대상 산출물을 Read. 리포트가 없으면 진행 거부 → `learning-audit` 먼저.

**2. 우선순위.** **P0(이탈 봉쇄) → P1 → 이해 부채** 순. **VAL P0급 fail(리포트 §6 판정표)은 마찰 P0와 동급**으로 이 순위에 편입. P0를 다 메우기 전에 P2 미용에 손대지 말 것(이탈하는 학습자는 P2를 볼 일이 없다). **단, ★구조 계약 fail(VAL 표의 ★ — 전체과제 사다리·ShadowBox·선산출 게이트 등 골격 부재)은 수술 스코프 밖** — 고치려 들지 말고 즉시 생성 스킬(html-coach/html-explain) 재생성 라우팅 + 사용자 에스컬레이션.

**3. 수술적 보강** — `references/prescription-recipes.md`.
- **마찰 P0**: 환경 온보딩(빠진 0번 단계)·화면불일치 경고(⌘R 류)·복구 단서를 *그 자리에* 추가.
- **이해 부채**: 결손 개념을 **처방 4종 세트**로 감싼다 — 일상 비유 1컷 → 왜(인과) 1줄 → 현장 1예시 → (mock이면) 가짜임 명시. 토대 개념은 spaced recall로 재등장.
- **보존 우선**: 작동하는 부분은 건드리지 않는다. 통째 재작성 금지(검증된 것이 날아간다). 결손만 외과적으로.

**4. 루프 폐쇄 (필수).** 보강 후 **`learning-audit`를 다시 호출** — 재audit는 learning-audit의 **re-audit 티어**로(초회 페르소나 동일 고정, VAL 재판정 범위 = 직전 fail 전부 + 수정 접촉 영역의 pass 항목). 탐지→수정→재검증이 한 사이클.
- **종료 계약**: 종료 = 이번 사이클 수정 대상 전부 해소 **AND** 신규 P0 = 0 **AND VAL P0급 fail = 0**(★구조 계약 fail은 재생성 라우팅으로 별도 — 이 계약으로 세지 않는다).
- 재audit에서 신규 P0 발견 시(신규 VAL P0급 fail 포함) 사이클 +1. **추가는 총 2회까지(최대 3사이클)**.
- 상한 도달 시: 잔여 발견을 severity별 목록으로 사용자에게 에스컬레이션하고 종료. 출하 결정권은 사용자에게 있다.
- **수정이 HTML을 건드렸으면** verification 재실행(html-core `references/verification-set.md` 실패 경로: 정적부 전체 + script 접촉 시 런타임 해당 항목) — 이 재실행은 사이클 카운트에 넣지 않는다.

**5. 마감 패스.** 종료 계약 충족 후, **이번 루프에서 새로 삽입한 산문(비유·왜·예시 등) 한정 humanize 스팟 패스** + VF-04(번역투 스모크) 재실행 — revise가 넣은 새 글이 이중 humanize 계약을 우회한 채 출하되는 걸 막는다.

**6. 보고.** 3컬럼 표로: **발견 ID(마찰 A-xx·이해 U-xx·VAL-xx) → 수술 내용 → 재audit 판정**. 뒤에 남은 미해결(왜 안 고쳤나: 범위·트레이드오프)·재생성 라우팅된 ★fail 목록 첨부.

## 처방 원칙
- 추상 지시를 검증 가능한 행위로(audit 리포트의 "방향"을 *구체 편집*으로).
- 한 결손에 한 처방. 과보강(텍스트 폭증)도 결함이다 — 가벼운 교안엔 가볍게.
- HTML 산출물이면 편집 안전(html-core §5: 재-Read 후 Edit, 함수형 치환) 준수.
- **읽기형(html-explain) 산출물이면 처방 원천 = expository-rules C1~C16**(환경 온보딩·복구 단서 같은 절차형 마찰 처방 대신 이해 처방 — 인라인 풀이·3구성·일상어 매핑·FAQ·진입점 — 중심). prescription-recipes의 처방 4종 세트(비유→왜→예시→mock 명시)는 이해 부채에 유형 무관 공통.

## Related
- 진단(입력): `learning-audit` (이 스킬은 그 리포트를 먹는다)
- 생성: `html-coach`
- 처방 출처: CS AX MVP 교안에서 김미정 진단 → 실제 배포본 반영으로 루프를 닫은 그 수정 패턴.
