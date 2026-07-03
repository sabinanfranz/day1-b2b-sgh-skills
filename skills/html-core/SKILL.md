---
name: html-core
description: INTERNAL — 직접 호출하지 마세요. html-explain·html-coach가 공유하는 standalone HTML 생산 엔진입니다(TDS 토스 비주얼 레이어·이중 humanize 패스·대용량/다중 생성공정·기본 인터랙션 9개·file:// 데이터 로딩·self-check grep 게이트·런타임 Preview 검증). 사용자 요청에 직접 트리거되지 않으며, 두 상위 스킬이 Read로 읽어 적용하는 공통 정본입니다.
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

**전체 흐름(정본)**: 초안 md → [humanize 1차] → 윤문된 md → HTML 변환(상위 스킬의 콘텐츠 규칙 적용) → self-check 1차 → [humanize 2차] → self-check 재실행((d) 번역투 스모크는 이 시점) → 런타임 Preview → 보고. 다른 곳의 순서 서술이 이와 다르면 이 줄이 정본.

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

> **구조 번역 레이어**(색·토큰 *위*의 층): 글 속에 이미 있는 구조(화자·대조·순서·병렬·핵심)를 형태로 번역할 땐 `references/visual-translation.md` — "꾸미지 말고, 보이게 하라". 장문(다모듈·수천 줄) 산출물에 페이지 단위 내비를 얹을 땐 `references/pagination.md`.

**폰트(0-의존성)**: `font-family:-apple-system,BlinkMacSystemFont,"Pretendard","Apple SD Gothic Neo","Malgun Gothic","맑은 고딕",system-ui,sans-serif;` (font import 금지).

## 2. 이중 humanize 패스 (Fidelity First)

직접 텍스트를 고치지 말고 `Skill` 도구로 `humanize-korean`을 호출(또는 `humanize-monolith` 에이전트). 의미·수치·인용·고유명사 100% 보존, 문체·리듬·AI 티만 손봄.

> **humanize 스킬 미설치 시(graceful 강등)**: 이 플러그인에는 humanize 스킬이 포함되지 않는다. 사용 가능한 스킬 목록에 없으면 두 패스를 **§6(d) 번역투 스모크 + (e)식 표본 사람 판독 + 아래 보존 원칙(의미·수치·인용·고유명사 불변) 하의 보수적 자체 윤문**으로 강등하고, §7 보고에 "humanize 강등 — 스킬 미설치"를 명시한다.

- **1차(HTML 변환 전)**: 원본 md 본문을 윤문 → 이후 변환 입력은 윤문본. 5,000자 이하면 `humanize-monolith`, 이상·정밀 필요 시 `humanize-korean` 파이프라인. 윤문 후 수치·고유명사 보존을 mapping 표로 1회 확인.
- **2차(self-check 통과 후)**: HTML 변환 중 새로 쓴 산문(FAQ 답변·일상어 풀이·Hero/TL;DR·사례 시사)에 다시 낀 AI 티 제거.
  - **윤문 대상**: 보이는 한글 산문(`<p>`·리스트·FAQ·Hero/TL;DR·표 셀 설명·캡션).
  - **절대 비대상**: 태그·속성·`class`/`id`/`href`/`data-*`·`<script>`·`<style>`·수치/단위/날짜·큰따옴표 인용문 내부·고유명사/약어 토큰(anchor 텍스트 포함)·Glossary 용어 키.
  - 윤문 결과를 되돌릴 때 태그·anchor·tooltip 1:1 보존 확인 → self-check 재실행으로 회귀 점검. 과윤문(>30%) 경고 시 1차 결과 유지.

## 3. 기본 인터랙션 9개 (모든 산출물 공통, 0-의존성)

1. Glossary modal(G 키/좌상단 버튼) — 12+ 항목  2. 셀 hover tooltip  3. 자가진단 체크리스트(5~7 + 자동 점수 + 3등급)  4. progress bar(스크롤, 상단 fixed)  5. 다크 모드 toggle(T 키 + localStorage)  6. FAQ accordion(8+)  7. 상단 검색(3자+ 매칭 highlight)  8. sticky TOC(좌측)  9. 북마크(B 키, localStorage 스크롤 위치).

> 절차·교안형은 여기에 **교안 전용 인터랙션(OS 토글·스텝 플레이어·hover 복사·cc-screen)**을 추가 — html-coach의 `references/procedural-interactions.md` 참고.

## 4. 기술 요구

HTML5 semantic · CSS Variables(TDS 토큰 + 다크) · Vanilla JS only(no framework·CDN·font import) · localStorage(theme·북마크·진척) · 모바일 반응형(≤600px) · 파일 200~400KB · 분량 페이지당 2,500~3,500줄(콘텐츠 가감).

## 5. 생성 공정 — 안 깨지게 만들기

- **한 번에 통째 Write 금지**(출력 토큰 ~32k 한계). ① 공유 셸 `_template.html` 먼저 만들어 각 페이지에 복사 → ② "섹션/블록 1개 = Edit 1개"로 청크 채움.
- 다중 페이지(Day1~N)는 **공유 셸 패턴**(인라인 CSS·JS·용어집 한 셸 공유). 동일 컴포넌트는 한 파일에서 추출 → node로 바이트 동일 주입 → `md5`/구조 카운트로 일관성 검증.
- **편집 안전**: `String.replace`의 `$`는 `$&`로 오염 → 치환은 함수형 `(m)=>...`. heredoc 대신 **Write + 백틱 템플릿 리터럴**. node 수정 후 같은 파일 Edit 전 **반드시 재-Read**.
- **데이터 로딩(file:// 제약)**: `fetch`/XHR/CORS 막힘 → 데이터는 `.js` 전역(`window.SEED={...}`) + `<script src>`. 외부 JSON fetch 금지.

## 6. 검증 — self-check grep + 런타임 Preview

> **일반 규칙**: 변형 패스 뒤에는 반드시 검증 재실행(검증 후 변형 금지).

**self-check grep 게이트(공통 항목)**: 상위 스킬이 자기 콘텐츠 항목을 추가한다. core가 강제하는 공통 항목:
- (a) 메타 표현 0 — `정정:`·`초기 plan`·`v1 → v2`·`오류였음` 등 작업 과정/버전이 본문에 새지 않음.
- (b) md 헤더 ↔ HTML section 1:1 매핑 100%(누락 0) — **기계 대조로 검증**: md 헤더 목록을 `grep '^#' 원본.md`로 추출, HTML의 section id/heading 목록을 node/bash로 추출(예: `node -e`로 `<section id=...>`·`<h2>/<h3>` 파싱)해 정규화 후 diff 0. 매핑 표를 footer/verification section에 노출하되, **footer 매핑 표는 그 결과의 사본일 뿐 증거가 아님**.
- (c) TDS 토큰 준수 — `--toss-blue` 등 `:root` 선언 / 토큰 선언부(`:root`·`[data-theme="dark"]`) **밖** hex 0건 / 인라인 px 하드코딩 카운트 보고 / `--toss-blue` 사용처가 강조·CTA·링크 외 0건 / 폰트 스택에 `-apple-system`+한글 폴백 / 한글 본문 `word-break:keep-all`.
- (d) 번역투 **스모크 테스트(나열 패턴 한정)** — humanize 2차 뒤 self-check 재실행 시점에 수행. 명사형 술어("~의 진입점/산출물입니다")·계사 직역("A를 B로 만들다")·모호한 명사화("~하는 감각")·용어 비일관(작동/동작 혼용) grep 0. 이 grep은 나열된 패턴만 잡는다 — **번역투 부재의 의미 보증은 humanize 2차 패스 + (e)식 표본 사람 판독**.
- (e) 판결-only 게이트(장면·일화·callout 한정) — "단순합니다"·"모든 것을 결정합니다"·"~와는 다릅니다"류 단정어가 인접 문장에 *왜/어떻게* 없이 등장하면 플래그. ⚠ grep은 어휘 티만 잡는다(위양성 높음) — **자동은 플래그까지, 판정은 사람**이 "장면이 이 결론을 벌었는가"(내용 규칙: coach b-1=judgment-architecture T1-1s / coach b-2=learning-architecture T1-s / explain=C16)로 판독. ※ 이 교리의 사본 3곳 — §8 사본 명단 따라 동반 갱신.
- (f) 수량 게이트 — Glossary 12+ · FAQ 8+ 카운트(§3 기준 미달 시 실패).

**실패 경로**: grep 위반 수정 후엔 전체 grep 게이트 재실행(부분 재실행 금지). 수정이 script·구조·인터랙션을 건드렸으면 런타임 Preview 해당 항목 재실행, 콘텐츠만이면 생략 가능.

**런타임 Preview(grep은 '있는지'만, 렌더로 '동작하는지')**:
1. 콘솔 오류 0  2. 인터랙션 실제 동작 — **§3 기본 9개 전부 + 상위 스킬이 추가한 인터랙션**  3. 구조 무결(태그 개폐 균형, `NaN`·`[object Object]`·깨진 따옴표·`${}` 잔재 0)  4. 다중 페이지면 공유 컴포넌트 일관성(`md5`/카운트)  5. 데이터↔본문 수치 단일 출처(동봉 `.js`와 일치, 필요 시 node 교차검증)  6. **게이트 적대 probe**(게이트 보유 산출물 한정 — b-1 ShadowBox·b-2 이중 졸업 게이트): ① 빈 입력·반복문자("ㅁ"×15) 제출 → 거부 확인  ② 학습자 입력 전 전문가 분포 DOM이 hidden/absent 확인  ③ ④단계(차이 서술) 빈값에서 다음 단계 잠김 확인. 조건부: 중규모 운영 배포물(judgment-architecture §6)이면 제출 스키마 `score` 필드 grep 0(O13).

> "고쳤다/된다" 주장 대신 위 증거로. Preview MCP 있으면 그걸로, 없으면 브라우저로.

**별도 레인 규약**: 별도 레인 = 작성 컨텍스트를 공유하지 않는 Task 서브에이전트. 입력 = (인용문 목록 + 출처 원문/실측 캡처 + 대상 HTML 경로), 출력 = 인용별 3값 판정(실재 확인/불일치/접근 불가). '접근 불가' → ⚠미검증 배지 유지로 라우팅.

## 7. 보고 (사용자에게)

분량(줄·KB) · section/glossary/인터랙션/FAQ 검증 · self-check 통과(2차 humanize 후 재검증 포함) · 매핑 표 100% · TDS 적용 · 1차 humanize(방식·등급·변경률) · 2차 humanize(범위·등급·구조 무손상) · 상위 스킬 고유 검증(html-explain: 이해 규칙 / html-coach: 학습 아키텍처 계약·라우팅 직무) · **⚠미검증 인벤토리**(항목·HTML anchor·필요 검수 주체·검수 후 제거 경로 — revision-contract R1~R6 준수) · **승격 후보(§8)**.

## 8. 결함 → 계약 승격

- **트리거**: 동일 결함 유형 2회 재발, 또는 audit 관통 패턴의 원인이 생성기 결함일 때.
- **라우팅 표**: 생산공정 → core §5·§6 / 이해 표면 → expository-rules C / 교안 표면 → instructional-rules C / b-2 구조 → learning-architecture T·L / b-1 구조 → judgment-architecture M·O·R / 진단 렌즈 → friction-taxonomy / 처방 → prescription-recipes.
- **교리 사본 명단 — 개정 시 동반 갱신**: '장면은 결론을 벌어야' = expository C16 · learning-architecture T1-s · judgment T1-1s.
- 실사용자 마찰 데이터 도착 시 persona-grid 캘리브레이션. *(자리표시)*
