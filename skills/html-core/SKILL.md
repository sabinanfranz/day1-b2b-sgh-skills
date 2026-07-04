---
name: html-core
description: INTERNAL — 직접 호출하지 마세요. html-explain·html-coach가 공유하는 standalone HTML 생산 엔진입니다(TDS 토스 비주얼 레이어·구조 번역 V1~V6 필수 스캔·페이지네이션 필수 판정·이중 humanize 패스·대용량/다중 생성공정·기본 인터랙션 9개+P·file:// 데이터 로딩·verification set(VF) 무조건 통과 게이트·validation 사이클 배선). 사용자 요청에 직접 트리거되지 않으며, 두 상위 스킬이 Read로 읽어 적용하는 공통 정본입니다.
---

> **번들 배치**: 이 플러그인의 다섯 스킬(html-coach·html-explain·html-core·learning-audit·learning-revise)은 형제 폴더로 함께 설치된다. 본문·참조 문서의 `html-core/...`·`learning-audit/...` 같은 스킬 경로 표기는 **이 스킬 폴더 기준 형제 디렉토리**(예: `../html-core/SKILL.md`)를 가리킨다.

# html-core — 공유 생산 엔진 (INTERNAL)

> 이 파일은 **직무(이해 vs 교안)와 무관한 공통 생산 인프라**만 담는다. 산출물의 *콘텐츠 규칙*은 상위 스킬이 갖는다:
> - 지식 이해형(독자=수용자, Bloom: Understand) → **html-explain**
> - 자기주도 교안형(학습자=행위자·전이, Bloom: Apply/Create) → **html-coach**
>
> 두 상위 스킬은 자기 SKILL.md를 적용할 때 이 파일을 Read로 읽어 아래 블록(§0~§8) 전부를 그대로 따른다.

## 0. 공통 입력 · 청중 · 산출 흐름

**입력(필수 2개)**: 원본 md 파일 경로 / 새 HTML 저장 경로. 하나라도 빠지면 묻고 진행. 저장 경로 기본값 = 원본과 같은 디렉토리, 확장자 `.html`.

**청중 정의(가장 보수적으로)**: 도메인 지식 0 · 본문 약어·외부 사례 사전지식 없음 · 30분 학습 후 핵심을 본인 말로 설명 가능해야 함. 검증 기준 모호 시 "가장 무지한 사람" 기준으로 작성.

**전체 흐름(정본)**: 초안 md → [humanize 1차] → 윤문된 md → HTML 변환(상위 스킬의 콘텐츠 규칙 + **구조 번역 V1~V6 신호 스캔·번역**, 번역 직후 VF-14 바이트 대조) → **페이지네이션 판정·적용**(pagination.md — 전 산출물 필수 계약) → VF 정적부 1차 → [humanize 2차] → VF 정적부 재실행(VF-04(구 (d)) 번역투 스모크는 이 시점) → 런타임 Preview(VF 런타임부) → **≪VF PASS 게이트≫** → **validation 사이클**(learning-audit가 유형별 validation set 심사 + 페르소나 워크스루 → learning-revise → re-audit, 종료 계약까지 — 상위 스킬 Workflow가 배선) → revise 신규 삽입 산문 한정 humanize 스팟 패스 + VF-04 재실행(+ 수정이 script 접촉 시 런타임 해당 항목) → 보고. 다른 곳의 순서 서술이 이와 다르면 이 줄이 정본.

## 1. 토스 디자인 시스템(TDS) 비주얼 레이어

적용 범위는 **비주얼 레이어**(색·타이포·여백·radius·그림자·모션 + UI chrome). 본문 사실·인용·수치는 humanize가 보존한다.

**토스 5원칙**: 간결함(한 화면 한 메시지)·명료함(쉬운 말·큰 글씨·명확한 위계)·여백(넉넉함=고급감)·부드러움(둥근 모서리·은은한 그림자·부드러운 전환)·신뢰(토스 블루를 신호색으로 절제).

**컬러 토큰** (`:root`, 라이트):
- `--toss-blue:#3182F6;` `--toss-blue-dark:#1B64DA;` `--toss-blue-bg:#E8F3FF;`
- `--bg:#FFFFFF;` `--surface:#F2F4F6;` `--bg-elevated:#FFFFFF;`
- `--text-strong:#191F28;` `--text:#333D4B;` `--text-weak:#6B7684;` `--text-disabled:#8B95A1;`
- `--border:#E5E8EB;` `--success:#15803D;` `--warning:#F59E0B;` `--danger:#F04452;`

**다크**(`[data-theme="dark"]`/`.dark`): `--toss-blue:#4593FC;` `--toss-blue-bg:#1A2733;` `--bg:#17171C;` `--surface:#202027;` `--bg-elevated:#26262C;` `--text-strong:#F2F4F6;` `--text:#D1D6DB;` `--text-weak:#8B95A1;` `--border:#2E2E36;`

**타이포 스케일**: Display `clamp(28px,5vw,44px)`/700/lh1.3/-0.02em · H2 `24~28px`/700 · H3 `20px`/600 · 본문 `16~17px`/400~450/**lh1.7** · 캡션 `13~14px`/`--text-weak` · 수치 카드 `32~40px`/700/`--toss-blue`(tabular-nums). 한글 본문은 `word-break:keep-all; letter-spacing:-0.01em`.

**스페이싱·형태**: 8pt 그리드 `--s1:4 --s2:8 --s3:12 --s4:16 --s5:24 --s6:32 --s7:48 --s8:64 --s9:96`(px) · radius `--r-sm:8 --r-md:12 --r-card:20 --r-pill:999` · 그림자 `--shadow-card:0 1px 3px rgba(0,0,0,.06),0 8px 24px rgba(0,0,0,.04)` · 컨테이너 max-width 720~840px, 모바일 좌우 패딩 20px.

**컴포넌트(토스 룩)**: 카드=`--surface`+radius20+shadow, 보더 없음, hover `translateY(-2px)`(200ms) · 버튼/CTA=토스 블루·흰 글씨·radius12·600·14×20 · 뱃지=pill·`--toss-blue-bg` 옅은 배경 · TOC/progress/active=토스 블루 · 모션 200~300ms `cubic-bezier(.25,.46,.45,.94)`, `prefers-reduced-motion`이면 제거.

> **절제 원칙**: 토스 블루는 강조/CTA/링크에만. 회색조+여백이 토스 룩의 90%, 블루는 10%.

> **구조 번역 레이어**(색·토큰 *위*의 층) — **전 산출물 필수**: `references/visual-translation.md`를 Read해 모든 블록에 V1~V6 신호 스캔을 의무 수행한다("꾸미지 말고, 보이게 하라" — 신호 없는 블록은 손대지 않는 판정까지가 의무, 스캔 결과는 보고에 기록). **페이지네이션 계약** — **전 산출물 필수**: `references/pagination.md`를 Read해 분량 판정을 명시 수행한다(다모듈 OR 3,500줄 초과 → 페이지 내비 의무 / 이하 단일 모듈 → 단일 페이지 모드 명시 기록). 검증은 VF-13·VF-14·VF-16.

**폰트(0-의존성)**: `font-family:-apple-system,BlinkMacSystemFont,"Pretendard","Apple SD Gothic Neo","Malgun Gothic","맑은 고딕",system-ui,sans-serif;` (font import 금지).

## 2. 이중 humanize 패스 (Fidelity First)

직접 텍스트를 고치지 말고 `Skill` 도구로 `humanize-korean`을 호출(또는 `humanize-monolith` 에이전트). 의미·수치·인용·고유명사 100% 보존, 문체·리듬·AI 티만 손봄.

> **humanize 스킬 미설치 시(graceful 강등)**: 이 플러그인에는 humanize 스킬이 포함되지 않는다. 사용 가능한 스킬 목록에 없으면 두 패스를 **verification set의 VF-04(번역투 스모크) + VF-05식 표본 사람 판독 + 아래 보존 원칙(의미·수치·인용·고유명사 불변) 하의 보수적 자체 윤문**으로 강등하고, §7 보고에 "humanize 강등 — 스킬 미설치"를 명시한다.

- **1차(HTML 변환 전)**: 원본 md 본문을 윤문 → 이후 변환 입력은 윤문본. 5,000자 이하면 `humanize-monolith`, 이상·정밀 필요 시 `humanize-korean` 파이프라인. 윤문 후 수치·고유명사 보존을 mapping 표로 1회 확인.
- **2차(self-check 통과 후)**: HTML 변환 중 새로 쓴 산문(FAQ 답변·일상어 풀이·Hero/TL;DR·사례 시사)에 다시 낀 AI 티 제거.
  - **윤문 대상**: 보이는 한글 산문(`<p>`·리스트·FAQ·Hero/TL;DR·표 셀 설명·캡션).
  - **절대 비대상**: 태그·속성·`class`/`id`/`href`/`data-*`·`<script>`·`<style>`·수치/단위/날짜·큰따옴표 인용문 내부·고유명사/약어 토큰(anchor 텍스트 포함)·Glossary 용어 키.
  - 윤문 결과를 되돌릴 때 태그·anchor·tooltip 1:1 보존 확인 → self-check 재실행으로 회귀 점검. 과윤문(>30%) 경고 시 1차 결과 유지.

## 3. 기본 인터랙션 9개+P (모든 산출물 공통, 0-의존성)

1. Glossary modal(G 키/좌상단 버튼) — 12+ 항목  2. 셀 hover tooltip  3. 자가진단 체크리스트(5~7 + 자동 점수 + 3등급)  4. progress bar(스크롤, 상단 fixed)  5. 다크 모드 toggle(T 키 + localStorage)  6. FAQ accordion(8+)  7. 상단 검색(3자+ 매칭 highlight)  8. sticky TOC(좌측)  9. 북마크(B 키, localStorage 스크롤 위치)  **P. 페이지 내비**(pagination.md 계약 — 분량 판정에 따라 렌더, 단일 페이지 모드면 미렌더가 정답. 페이지 모드에서 4·7·9는 pagination.md의 페이지 모드 재정의를 따름).

> 절차·교안형은 여기에 **교안 전용 인터랙션(OS 토글·스텝 플레이어·hover 복사·cc-screen)**을 추가 — html-coach의 `references/procedural-interactions.md` 참고.

## 4. 기술 요구

HTML5 semantic · CSS Variables(TDS 토큰 + 다크) · Vanilla JS only(no framework·CDN·font import) · localStorage(theme·북마크·진척) · 모바일 반응형(≤600px) · 파일 200~400KB · 분량 페이지당 2,500~3,500줄(콘텐츠 가감).

## 5. 생성 공정 — 안 깨지게 만들기

- **한 번에 통째 Write 금지**(출력 토큰 ~32k 한계). ① 공유 셸 `_template.html` 먼저 만들어 각 페이지에 복사 → ② "섹션/블록 1개 = Edit 1개"로 청크 채움.
- 다중 페이지(Day1~N)는 **공유 셸 패턴**(인라인 CSS·JS·용어집 한 셸 공유). 동일 컴포넌트는 한 파일에서 추출 → node로 바이트 동일 주입 → `md5`/구조 카운트로 일관성 검증.
- **편집 안전**: `String.replace`의 `$`는 `$&`로 오염 → 치환은 함수형 `(m)=>...`. heredoc 대신 **Write + 백틱 템플릿 리터럴**. node 수정 후 같은 파일 Edit 전 **반드시 재-Read**.
- **데이터 로딩(file:// 제약)**: `fetch`/XHR/CORS 막힘 → 데이터는 `.js` 전역(`window.SEED={...}`) + `<script src>`. 외부 JSON fetch 금지.

## 6. 검증 — Verification Set(기계 게이트) + Validation 사이클(의미 게이트)

> **일반 규칙**: 변형 패스 뒤에는 반드시 검증 재실행(검증 후 변형 금지).

**① Verification Set — 실행 정본 = `references/verification-set.md`.** **VF-01~15**는 전 산출물이 **무조건 통과**해야 하는 기계·런타임 게이트 — 정적부(VF-01~06·13~15, 구 (a)~(f) 포함)와 런타임부(VF-07~12). **VF-16**(신호 스캔 적정성 [H])은 VF PASS 전제조건이 아니라 validation 단계에서 learning-audit가 심사. **실패 경로·재실행 범위·루프 캡(동일 항목 3연속 OR 총 5회 초과 → §8 승격 검토+에스컬레이션)의 단일 정본도 그 파일이다.** 상위 스킬은 자기 콘텐츠 self-check 항목을 이 세트에 추가한다. "고쳤다/된다" 주장 대신 VF 결과표로. Preview MCP 있으면 그걸로, 없으면 브라우저로.

**② Validation 사이클 — VF PASS 후, 의미·학습 효과의 합격 판정.** 집행자 = **learning-audit(별도 레인)**이 유형별 validation set(learning-audit/references/의 `validation-set-explain.md`(VAL-E) / `validation-set-b2.md`(VAL-B2) / `validation-set-b1.md`(VAL-B1))을 페르소나 워크스루와 함께 심사 → fail·발견을 learning-revise가 수술 → re-audit(동일 페르소나 + VAL 재판정) → **종료 = 전부 해소 AND 신규 P0=0 AND VAL P0급 fail 0**(최대 3사이클, 초과 시 에스컬레이션). ★구조 계약 fail은 수술 불가 — 상위 스킬 재생성 라우팅. 상세 배선은 각 SKILL.md Workflow와 learning-audit·learning-revise가 정본.

**별도 레인 규약**: (a) **일반 정의** — 별도 레인 = 작성 컨텍스트를 공유하지 않는 Task 서브에이전트(저자≠검수). learning-audit 등 검수 레인 호출은 이 정의만 따르고, I/O는 각 레인의 정본(예: audit = output-schema)이 정한다. (b) **인용 검증 레인 한정 I/O** — 입력 = (인용문 목록 + 출처 원문/실측 캡처 + 대상 HTML 경로), 출력 = 인용별 3값 판정(실재 확인/불일치/접근 불가). '접근 불가' → ⚠미검증 배지 유지로 라우팅.

## 7. 보고 (사용자에게)

분량(줄·KB) · **VF 결과표**(항목 ID별 pass/fail/해당없음 + 재실행 횟수 — verification-set.md §보고) · **구조 번역 스캔 기록**(블록 수·신호 검출·번역 수) · **페이지네이션 판정 기록**(내비/단일 페이지 모드 + 근거) · 1차 humanize(방식·등급·변경률) · 2차 humanize(범위·등급·구조 무손상) · **validation 사이클 요약**(티어·VAL 판정표·발견→수술→재판정·사이클 수·잔여 P1 이하 목록) · 상위 스킬 고유 검증(html-explain: 이해 규칙 / html-coach: 학습 아키텍처 계약·라우팅 직무) · **⚠미검증 인벤토리**(항목·HTML anchor·필요 검수 주체·검수 후 제거 경로 — revision-contract R1~R6 준수) · **승격 후보(§8)**.

## 8. 결함 → 계약 승격

- **트리거**: 동일 결함 유형 2회 재발, 또는 audit 관통 패턴의 원인이 생성기 결함일 때.
- **라우팅 표**: 생산공정 → core §5·§6 / 기계 검증 게이트 → **verification-set.md VF** / 합격 기준 → **learning-audit/references/validation-set-*.md VAL** / 이해 표면 → expository-rules C / 교안 표면 → instructional-rules C / b-2 구조 → learning-architecture T·L / b-1 구조 → judgment-architecture M·O·R / 진단 렌즈 → friction-taxonomy / 처방 → prescription-recipes.
- **교리 사본 명단 — 개정 시 동반 갱신**:
  - '장면은 결론을 벌어야' = expository C16 · learning-architecture T1-s · judgment T1-1s · **VF-05** · **VAL-E-10 · VAL-B2-04 · VAL-B1-04**(재구성 행).
  - 'validation set ↔ 원천 self-check' = VAL-E ↔ expository-rules · VAL-B2 ↔ learning-architecture+instructional-rules · VAL-B1 ↔ judgment-architecture — **원천 개정 시 해당 VAL 행 동반 갱신**.
  - '전 산출물 audit 필수(quick 이상)' = html-coach SKILL Workflow 4 ↔ learning-architecture §설계 후 ↔ html-explain SKILL Workflow 4.
- 실사용자 마찰 데이터 도착 시 persona-grid 캘리브레이션. *(자리표시)*
