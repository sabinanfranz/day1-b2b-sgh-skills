---
name: html-coach
description: 학습자가 산출물 '밖에서' 절차를 직접 수행하고 새 문제에 전이하도록 비계하는 자기주도 교안 HTML을 만든다. 단순 md→html 변환이 아니라 교수설계 학습 아키텍처(전체과제 사다리·비계 페이드 A→B→C→D·이중 졸업 게이트·반증가능 함정 검수·나선 전이·로제타 앵커·개념 깊이 다이얼="비개발자가 기술 개념(RAG·agent 등)을 어느 깊이로 배워야 AI에게 지시할 수 있나"의 지시 가능 리터러시)를 적용한다. 성공=학습자가 새 상황에서 그 일을 직접 해낸다(Bloom: Apply/Create, 전이). 두 갈래를 포함한다 — 절차형(b-2)=도구를 직접 조작하는 실습(설치·셋업·CLI 지휘(예: Claude Code)·빌더 워크플로·단계별 따라 만들기)→learning-architecture.md / 판단형(b-1)=정답이 없는 의사결정·모호 발화 되묻기·비즈니스 레버 판단 같은 '사고 실습'을 전문가 분포 대조로 자기주도 훈련→judgment-architecture.md(+중규모 인간강사 운영 §6). Use when 사용자가 학습자가 따라 하고 전이해야 하는 실습/절차/교안 .md를 standalone HTML 교안으로 만들어 달라 할 때. Trigger keywords "교안 html", "튜토리얼 html", "실습 html", "설치 가이드 따라하기 html", "CLI 교안", "claude code 교안", "단계별 따라하기 html", "워크스루 html", "온보딩 절차 html(따라하기형)", "step by step html", "판단 교안 html", "사고 실습 html", "의사결정 훈련 html", "되묻기 훈련 html", "ShadowBox 교안". Do NOT use when 읽어서 이해만 시키면 되는 설명·리서치·리포트·정책·분석형 문서(독자=수용자, 단방향, Bloom Understand)면 → html-explain 사용. 절차어가 섞여도 학습자가 산출물 밖에서 직접 실행/전이하지 않으면 html-explain. 단순 md preview·기존 HTML 수정·debug·외부 의존성(React·Vue·CDN) OK한 정식 페이지도 비대상.
---

> **번들 배치**: 이 플러그인의 다섯 스킬(html-coach·html-explain·html-core·learning-audit·learning-revise)은 형제 폴더로 함께 설치된다. 본문·참조 문서의 `html-core/...`·`learning-audit/...` 같은 스킬 경로 표기는 **이 스킬 폴더 기준 형제 디렉토리**(예: `../html-core/SKILL.md`)를 가리킨다.

# 자기주도 교안 HTML (html-coach)

## Purpose
학습자(=행위자)가 산출물 **밖에서** 절차를 직접 수행하고 **새 문제에 전이**하도록 비계하는 교안을 만든다(Bloom: Apply/Create). 이건 **단순 md→html 변환이 아니다** — 교수설계 학습 아키텍처를 적용하지 않으면 "복붙 졸업·전이 실패"하는 교안이 나온다. 산출물은 읽고 끝나는 콘텐츠가 아니라, 학습자가 **다른 곳에서 돌리는 활동 루프**(Claude Code 지휘·설치·셋업·빌더 워크플로)를 단계별로 코칭하는 코치다.

## 경계 — 이 스킬인가, html-explain인가 (한 질문)
> **"학습자가 이 산출물 '밖에서' 무언가를 직접 생성·실행·조작하는가?"**
> **예(밖에서 직접 수행·전이) = html-coach (이 스킬).** 아니오(읽고 이해하면 끝) = html-explain.

라우팅 노트: "설치/CLI/플로우" 절차어 자체로 이 스킬을 확정하지 **않는다**. **"직접 수행·전이" 신호와 AND**일 때만 coach. 읽기만 하는 절차 설명서·"절차를 설명하는 리서치"는 html-explain. 모호하면 기본값 html-explain. 일회성 셋업(예: 설치 한 번)은 coach지만 아래 학습 아키텍처를 **T1만** 적용한다(§Workflow 1 스케일 규칙).

## Workflow

**1. 먼저 어느 학습 아키텍처인지 가르고 설계한다 — b-1(판단형) vs b-2(절차형) (HTML 쓰기 전).**
> **분기 질문**: 학습자가 산출물 밖에서 하는 것이 *도구를 손으로 조작·작동*시키는 일("맞나?"=작동/안 작동으로 **반증 가능**)인가, 아니면 *판단·결정*("맞나?"에 **객관 정답 없음**, 반증 불가)인가? 도구 조작=b-2, 판단=b-1. (둘이 섞이면 둘 다 적용.)

**1·b-2 — 절차형**: `references/learning-architecture.md`를 Read한다(교안 골격).
- **스케일 판정**: 일회성 수행인가(→ T1 MUST 4개(T1-1~3+T1-s)만), 반복·전이 목표 기능 학습인가(→ T1 + T2 7개).
- **T1(모든 교안)**: 전체과제 사다리(매 단계 보이는 결과·walking skeleton) · 이중 졸업 hard gate(작동+자기말 설명, 형식 점검 금지 + 질 바닥·비위협 안내) · 반증가능 함정 ≥1(예/아니오 판정 검수). 장면·명령 블록은 **T1-s 무결성 계약**("지시는 이유를, 장면은 결론을 벌어야" — 지시-only 금지·실패 인과·실측+시효·경로 선택 근거).
- **T2(다모듈 학습교안)**: 비계 페이드 A→B→C→D · 명료화(나쁜/좋은 지시 대비) · teach-back(AI에게 거꾸로 가르치기) · 나선 전이(혼자 한 바퀴 + 도메인 밖 캡스톤) · productive failure 배치 · 로제타 앵커 · **개념 깊이 다이얼(T2-7 — 기술 개념을 몰라도됨/재인/지시 가능/이해 4눈금에 배정, '지시 가능'은 개념 브리핑 카드+지시 게이트로)**.
- **모듈 사다리 표**(단계 / 끝나면 보이는 것 / 새 개념 1개 / 비계 라벨)를 먼저 짜고, **T2면 개념 인벤토리+깊이 배정 표(T2-7)도 함께** 사용자에게 확인받는다.

**1·b-1 — 판단형**: `references/judgment-architecture.md`를 Read한다(판단 교안 골격).
- **심장**: 정답 채점을 버리고 → "전문가 분포와의 거리 + 차이의 자기서술". **입력 계약**: content.md에 전문가 기준(결정점·순위·근거·함정·의견분산)이 있나? 없으면 AI 초안 + `⚠ 미검증` 배지(AI는 기준 *운반자*이지 생성자 아님). 초안 분포는 **§1-2 생성 계약**으로 — 증거 인용 · 우선순위 페르소나 패널(다수/갈림/함정 기계 도출) · 갈림 ▸양진영+왜 · 날조 검증 레인 분리.
- **T1(모든 b-1 교안)**: ShadowBox 셀(①순위+근거 → ③전문가 분포 다수+소수 → ④차이 자기서술) · 선산출-후피드백 게이트 · 함정 케이스. 결정점 장면은 **T1-1s 장면 계약**("장면은 결론을 벌어야" — self-contained·판결-only 금지·인과 다리·앵커 일관). **§5 메커니즘 정합성 M1~M7**(점수 금지·갈림 밴드·④ 게이트·질 게이트 등).
- **T2(다모듈)**: think-aloud 모델링 · faded 대조 · comparative calibration · grounded AI-foil(판정자 ❌) · 인공 피드백 루프 · reflection 게이트 · 로제타.
- **§6 운영 모델 — 중규모(8~30)+인간 강사 동기 라이브면 적용**: O1~O21(세션 안무 90분 6국면 · 거리 triage k=min(n,6) · 강사를 코드로 강등하는 자기주도 보존 · 무-AI 거리계산·대시보드 · 점수 없는 진전 신호). *AI 코치/소·대규모는 §6 말미 변형 한 줄.*
- 전문가 분포·함정·루브릭·밴드는 **상류 content.md가 공급**(SKILL이 생성하면 §1 위반).

**1-공통 — 기존 산출물의 개정·병합이면(b-1/b-2 무관)** `html-core/references/revision-contract.md`(정본)를 Read — 불가침 존 열거 → grep-before-edit(행번호 스테일) → 전후 지표 대조 → 재포맷 시 verbatim 충실도 감사 → 저자≠검수 → 리뷰 제안도 base 대조. (b-1 불가침 존 예시는 judgment-architecture §7 보조 참조 / b-2의 불가침 존 예: 졸업 게이트 로직·스텝 플레이어·비계 라벨·섹션 id.)

**2. 공유 생산엔진 적용.**
같은 플러그인의 `../html-core/SKILL.md`를 Read해 TDS 비주얼(+**구조 번역 V1~V6 필수 스캔·페이지네이션 필수 판정**) · 이중 humanize · 생성공정(다중 페이지 공유 셸) · 기본 인터랙션 9개+P · file:// 데이터 · 검증 · 보고를 따른다.

**3. 교안 콘텐츠 규칙 입히기.**
- `references/instructional-rules.md` — C11(내부 코드 라벨 금지)·C12(도구 화면 실측)·C13(느슨한 정답 기준)·C15(현재 상황→이번 목표)·C14(설치 링크). 필요 시 이해 규칙(html-explain의 expository-rules: 약어·용어·FAQ)도 차용.
- `references/procedural-interactions.md` — OS 토글·스텝 플레이어·hover 복사·cc-screen(터미널 화면).

**4. 검증 — 루프를 닫는다.**
- **verification**: `html-core/references/verification-set.md`(**VF-01~15 무조건 통과 게이트** — VF-16(신호 스캔 적정성)은 validation 단계에서 audit가 심사. 판결-only 플래그 VF-05(구 (e))는 **사람이 T1-1s "장면이 결론을 벌었는가"로 판독**) + instructional-rules §self-check + procedural-interactions §self-check(해당 인터랙션 사용 시) + **해당 아키텍처 §self-check**(b-2: `learning-architecture` / b-1: `judgment-architecture` §1-2·T1-1s 포함 + 중규모면 §6 O-라인 + 개정이면 revision-contract R-라인). 실패 경로·루프 캡은 verification-set.md가 단일 정본.
- **내장 페르소나 사전필터(축소 역할)**: 저자 레인에서 즉시 고칠 수 있는 기계적 마찰만 잡는 저비용 필터 — 발견 즉시 반영 → 재검증. audit의 대체가 아니다(아래 validation이 항상 돈다).
- **validation 사이클(전 산출물 필수)**: VF PASS 후 **learning-audit를 별도 레인(규약: html-core §6)으로 호출** — 티어: 단일 모듈 소형 b-2 = quick / b-1 또는 T2 다모듈 = full. audit는 해당 validation set(`learning-audit/references/validation-set-b2.md` 또는 `validation-set-b1.md`) 심사 + 페르소나 워크스루(b-1 고유 P0 2종은 friction-taxonomy 렌즈 F)를 수행, 발견은 output-schema 리포트(ID·VAL 판정표 포함)로 learning-revise 레인에 인계. **종료 기준** = learning-revise 종료 계약(전부 해소 AND 신규 P0=0 AND VAL P0급 fail 0, 최대 3사이클) 준수. **★구조 계약 fail(VAL 표의 ★)은 수술 불가 — 이 스킬로 재생성 라우팅 + 사용자 에스컬레이션.** P1 이하 잔여는 보고에 명시.

**5. 보고.**
html-core §7(VF 결과표·스캔/페이지네이션 판정 기록·validation 사이클 요약 포함) + 적용 아키텍처 계약 충족표(b-2: T1 4개/해당 시 T2 7개 · b-1: T1 + 해당 시 T2 + 중규모면 §6 O-라인) + 적용 분기(b-1/b-2)·스케일 티어 + audit/revise 레인 요약(VAL 판정표 + P1 이하 잔여).

## When NOT to Use
- 읽어서 이해만 시키면 되는 설명·리서치·리포트형 → **html-explain**
- 단순 md preview·기존 HTML 수정·debug·외부 의존성 OK한 정식 페이지

## Related
- 공유 엔진: `html-core` (INTERNAL)
- 설명·이해형은: `html-explain`
- 학습 아키텍처 계약(핵심): `references/learning-architecture.md` (b-2 절차형) · `references/judgment-architecture.md` (b-1 판단형 + §6 중규모 인간강사 운영)
