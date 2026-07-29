# day1-b2b-sgh-skills

Day1 B2B 본부 AX팀에서 사용하는 Claude Code 스킬 배포용 마켓플레이스.

## 설치

Claude Code 세션에서:

```
/plugin marketplace add sabinanfranz/day1-b2b-sgh-skills
/plugin install validated-plan@day1-b2b-sgh-skills
/plugin install srt-qa-pipeline@day1-b2b-sgh-skills
/plugin install development-harness@day1-b2b-sgh-skills
/plugin install html-edu-suite@day1-b2b-sgh-skills
/plugin install ax-driver-tree@day1-b2b-sgh-skills
```

로컬 경로로 테스트 시:

```
/plugin marketplace add C:\Users\admin\Desktop\B2B\day1-b2b-sgh-skills
/plugin install srt-qa-pipeline@day1-b2b-sgh-skills
```

## 포함 플러그인

### validated-plan

계획과 검증 기준을 함께 성숙시킨 뒤 실행·Gap 보완까지 완주하는 자기강화 루프.

포함 스킬:

- `validated-plan` — Clarify → Plan v1 → Validation v1 → 메타 검증 → Validation v2 → Plan v2 → 실행 → Gap 보완 풀 루프
- `validated-plan-only` — Step 0~6만 실행해 `plan-v2.md` + `validation-v2.md`만 산출

트리거 예시:

- "{주제}를 위한 계획을 짜"
- "validated plan"
- "검증 기반 계획"

**아티팩트 경로**: `.claude/plans/{task-slug}/` (v0.3.0부터. 이전 버전은 `.omc/plans/`였음 — 진행 중인 계획이 있으면 폴더를 옮긴 뒤 업그레이드할 것)

---

### development-harness

장기 개발 작업을 위한 **상위 오케스트레이션 하네스**. 작업을 R1~R6 여섯 축으로 난이도 sizing하고 Level 0~3 하네스로 라우팅하며, 검증(verification)/검수(validation) 분리·레벨별 evidence·정합성(alignment)·핸드오프(resume contract)를 강제한다.

포함 스킬:

- `development-harness` — SKILL.md + 참조 3종 (`rulebook-v2.md` 전체 규칙 · `templates.md` 아티팩트 템플릿 · `examples.md` 좋은/나쁜 sizing 예시)

핵심 규칙 (v2.1):

- 점수 매핑: 0축=L0 직접 수정 · 1~2축=L1 경량 계획 · 3~4축=L2 검증/검수 · 5~6축=L3 validated-plan 위임
- 강제 상향: R4(리스크)/R5(검수) 체크 하나라도 = 최소 L2 · 스키마/API/사용자 대면 변경 = 최소 L2 · Wave 전체/Complex = L3. 최종 레벨 = max(점수 레벨, 강제 레벨)
- 완료 = 검증 + 검수 + evidence + alignment + 핸드오프 5개 전부 ("테스트 통과 ≠ 검수")

트리거 예시:

- "development harness"
- "R1~R6", "난이도 sizing"
- "handoff-ready", "resume contract", "작업 하네스"

**validated-plan 연계**: Level 3 작업은 `validated-plan` 스킬을 실행 커널로 호출한다. Level 0~2는 단독 동작하지만, Level 3까지 쓰려면 `validated-plan` 플러그인을 함께 설치할 것.

---

### srt-qa-pipeline

한국어 강의 SRT 자막 검수·교정 4단계 파이프라인.

**포함 스킬**:

- `srt-preprocess` — SRT → 1차 전처리 MD (타임코드·HTML 제거)
- `subtitle-glossary` — 1차 전처리 MD → 그로서리 JSON (Type 1 문맥 오기 · Type 2 표기 오기 · Type 3 발화 패턴 오기 8종)
- `srt-qa-pipeline` — 오케스트레이터 (SRT → MD → JSON → 교정 SRT → Diff 리포트 MD)

**포함 리소스**:

- `scripts/apply_glossary_to_srt.py` — 글로서리 교정을 원본 SRT에 정확히 적용하는 Python 스크립트 (플러그인에 번들, 별도 다운로드 불필요)

**선행 조건**:

- Python 3.10 이상 (`python`, `py`, `python3` 중 하나로 실행 가능)
- Node.js 16 이상

**트리거 예시**:

- "자막 교정 파이프라인"
- "srt qa"
- "srt 자동 교정"
- "자막 풀 파이프라인"

**사용**:

```
/srt-qa-pipeline "C:/path/to/자막.srt"
```

산출물은 SRT와 같은 폴더에 생성:

- `*_1차 전처리.md` — 타임코드·HTML 제거된 순수 텍스트
- `*_glossary.json` — 검수 결과 (Type 1/2/3 + 판단 근거)
- `*_corrected.srt` — 글로서리 반영된 교정 SRT (타임코드·번호 보존)
- `*_diff_report.md` — 블록별 BEFORE/AFTER 비교, 한 블록 다중 엔트리 중복 포함

**크로스 플랫폼**: Windows에서 1차 검증됨. macOS/Linux도 기본 지원하나 이슈 발견 시 GitHub Issue로 제보 바람.

**기존 로컬 스킬 충돌 시**: `~/.claude/skills/srt-preprocess`·`subtitle-glossary`·`srt-qa-pipeline`을 이미 직접 설치해 두었다면, 플러그인 설치 전에 백업 후 제거 권장. 이름 경합 시 Claude Code 기본 해석에 따라 우선순위가 불안정할 수 있음.

### html-edu-suite

`.md` 문서를 **standalone HTML 학습자료**(외부 의존성 0, `file://`로 열림, 토스 디자인 비주얼)로 만드는 교수설계 스위트. 단순 변환이 아니라 학습 아키텍처 계약을 강제한다.

포함 스킬 (5개가 한 세트 — 함께 설치됨):

- `html-explain` — 읽고 **이해**시키는 문서용 (리서치·리포트·정책·개념 설명). C1~C16 이해 규칙
- `html-coach` — 학습자가 직접 **수행·전이**하는 교안용. 두 갈래: b-2 절차형(설치·CLI 지휘·빌더 실습 — T1×4+T2×7 계약: 전체과제 사다리·이중 졸업 게이트·반증가능 함정·비계 페이드 A→D·개념 깊이 다이얼 등) / b-1 판단형(정답 없는 의사결정 훈련 — ShadowBox·전문가 분포 대조)
- `html-core` — 두 스킬이 공유하는 생산엔진 (INTERNAL, 직접 호출 안 함)
- `learning-audit` — 만든 교안을 순진한 학습자 페르소나로 **진단** (read-only)
- `learning-revise` — 진단 리포트를 받아 P0부터 **수술 보강** (audit⇄revise 루프, 최대 3사이클)

트리거 예시:

- "이 md 시각화해줘", "리서치 html로" → html-explain
- "교안 html", "튜토리얼 html", "따라하기 html" → html-coach
- "교안 진단해줘", "이탈 지점 분석" → learning-audit
- "진단 결과 반영해서 보강" → learning-revise

**선택 의존**: `humanize-korean` 스킬이 설치돼 있으면 이중 윤문 패스가 돌고, 없으면 번역투 스모크 검사로 자동 강등된다(동작에는 지장 없음). 런타임 검증은 Preview MCP가 있으면 사용, 없으면 브라우저로 수동 확인.

**기존 로컬 스킬 충돌 시**: `~/.claude/skills/`에 같은 이름(html-coach 등)을 직접 설치해 두었다면 플러그인 설치 전에 백업 후 제거 권장.

---

### ax-driver-tree

회사명 하나만 주면 **공개자료만으로** 사전 미팅용 드라이버 가설을 만드는 분석 파이프라인. 전제는 "이 작업의 유일한 실패 모드는 그럴듯한 헛소리"라는 것이다 — LLM은 재무제표를 안 읽어도 분해식을 쓰고, 신년사를 안 봐도 "AI 기반 개인화 강화"라고 쓴다. 그걸 막는 장치가 스킬의 본체다.

포함 스킬:

- `ax-driver-tree` — SKILL.md + 참조 7종 (`collection.md` 9레인 수집·5단 폴백 · `hypothesis-gap.md` 소스 간 충돌 가설 · `decomposition.md` 2단 분해와 검사 5종 · `filters.md` 동어반복·진입장벽 · `precedent.md` 타사 사례 · `kpi-relink.md` KPI 재정의 · `modes.md` 배치·인터뷰·업종자산 모드)

핵심 설계:

- **참신함은 수집이 아니라 대조에서 나온다** — 공개자료는 경쟁 대행사도 똑같이 읽는다. 값은 같은 자료를 시간축(사라진 말·새로 나온 말)과 소스축(말 vs 돈 vs 사람 vs 애널리스트 압박)으로 잘랐을 때 나온다
- **분해 축은 발명하지 않고 공시에서 가져온다** — 1단은 공시 세그먼트로 덧셈, 2단만 곱셈으로 추론. 단위 상쇄·이중 계산·통제 가능성·덧셈 위장·카운트형 항 5종 검사를 통과해야 다음으로 넘어간다
- **진부함은 "흔한 말"이 아니라 "누구나 할 수 있는 일"** — 판정 기준은 진입장벽("경쟁사가 이걸 하려면 뭐가 막히나"). 탈락이 아니라 **승격** 판정이므로 낯선 후보가 먼저 죽지 않는다
- 사람은 게이트 2개(목표 선택 · 세그먼트 선택)에서만 개입한다. 선택지 3개·설명 1줄 상한 강제 — 게이트에 분석 결과를 늘어놓으면 예산이 깨진다

트리거 예시:

- "{회사명} 사전 분석"
- "드라이버 도출", "레버 분해", "선행지표"
- "AX 과제 우선순위", "로직 트리"
- "충돌 가설", "KPI 재정의", "배치 분석"

산출물은 작업 폴더에 생성:

- `{회사명}_드라이버.md` — 시계열 대조 / 충돌 가설 / 2단 분해 / 승격 드라이버 3~5개 / 잔류 후보 / **못 채운 것(= 미팅 질문 목록)**
- `_수집/{회사명}/1_신년사.md` … `9_공표목표.md` — 레인별 원문 캐시. 재실행 시 수집(예산의 33%)을 건너뛴다

**소요 시간**: 기본 약 60분(사용자 대기 포함), 축소 모드 40분. 캐시가 있는 재실행은 더 짧다.

**상장사 전제**: 비상장이면 공시 세그먼트(S2)와 레인 6·7·9가 비어 시작 전에 알린다. 시계열 2시점을 5단 폴백까지 못 채우면 **일부러 멈춘다** — 시계열 없이 완주하면 어느 회사에나 해당되는 일반론이 나오고, 그게 이 스킬이 막으려는 바로 그 실패다.

**기존 로컬 스킬 충돌 시**: `~/.claude/skills/ax-driver-tree`를 직접 설치해 두었다면 플러그인 설치 전에 백업 후 제거 권장.

## 온보딩 · 학습 자료

`development-harness`·`validated-plan`을 처음 접하는 팀원을 위한 학습 자료를 [`docs/`](docs/)에 두었다. 스킬을 설치·실행하기 전에 "무엇을 하는 도구이고 언제 쓰는가", 그리고 "왜 이렇게 만들었나"를 먼저 잡는 용도 — 집 수리·인테리어 공사 비유로 설명한다.

- [docs/development-harness-정리.html](docs/development-harness-정리.html) — development-harness 시각 학습본 (용어집·검색·다크모드·FAQ·자가진단 등 인터랙션, 외부 의존성 0인 standalone HTML)
- [docs/validated-plan-정리.html](docs/validated-plan-정리.html) — validated-plan 소개·학습본 (Level 3 실행 커널)
- [docs/PHILOSOPHY.html](docs/PHILOSOPHY.html) — 설계 철학: 다섯 가지 믿음 + 재귀적·모듈적 작업 구조 (`.md` 원본 동봉)

standalone HTML이라 브라우저로 바로 열면 된다. 자세한 안내·읽는 순서는 [docs/README.md](docs/README.md).
학습 자료는 **소개용 요약**이며, 강제되는 전체 규칙은 `skills/development-harness/`의 정본을 따른다.

## 의존성

- **validated-plan / development-harness**: 순정 Claude Code만으로 동작 — **OMC 불필요** (v0.3.0부터). 서브에이전트 위임은 내장 `general-purpose` 에이전트 + 스킬에 내장된 역할 프롬프트(planner/critic/architect/executor)로 실행된다. development-harness의 Level 3만 validated-plan 플러그인이 필요.
- **srt-qa-pipeline**: Python 3.10+ · Node.js 16+ 필요. OMC 의존성 없음
- **html-edu-suite**: 순정 Claude Code만으로 동작 — **OMC 불필요**. `humanize-korean`(선택, 없으면 자동 강등) · Preview MCP(선택, 없으면 수동 확인). 검증 스크립트에 Node.js 권장
- **ax-driver-tree**: 순정 Claude Code만으로 동작 — **OMC 불필요**. 번들 스크립트·외부 런타임 없음(Python·Node 불필요). 단 웹 접근(`WebSearch`/`WebFetch`)과 서브에이전트 팬아웃을 쓰므로 **네트워크가 필요**하다

## 디렉터리 구조

```
day1-b2b-sgh-skills/
├── .claude-plugin/
│   └── marketplace.json
├── README.md
├── docs/                   # 온보딩·학습 자료 (development-harness/validated-plan 소개·철학 md·html)
└── skills/
    ├── validated-plan/SKILL.md
    ├── validated-plan-only/SKILL.md
    ├── development-harness/
    │   ├── SKILL.md
    │   └── references/
    │       ├── rulebook-v2.md
    │       ├── templates.md
    │       └── examples.md
    ├── srt-preprocess/SKILL.md
    ├── subtitle-glossary/SKILL.md
    ├── srt-qa-pipeline/
    │   ├── SKILL.md
    │   └── scripts/
    │       └── apply_glossary_to_srt.py
    ├── html-explain/       # SKILL.md + references/ (expository-rules)
    ├── html-coach/         # SKILL.md + references/ (learning·judgment-architecture 외 4종)
    ├── html-core/          # SKILL.md + references/ (revision-contract·pagination·visual-translation·verification-set)
    ├── learning-audit/     # SKILL.md + references/ (persona-grid·output-schema·friction-taxonomy·validation-set-{explain,b2,b1})
    ├── learning-revise/    # SKILL.md + references/ (prescription-recipes)
    └── ax-driver-tree/     # SKILL.md + references/ (collection·hypothesis-gap·decomposition·filters·precedent·kpi-relink·modes)
```

## 스킬 추가 방법

1. `skills/<skill-name>/SKILL.md` 생성 (frontmatter 포함)
2. `.claude-plugin/marketplace.json`의 `plugins[].skills` 배열에 경로 추가 (또는 새 플러그인 엔트리 추가)
3. 리소스 스크립트가 있다면 `skills/<skill-name>/scripts/` 하위에 배치
4. `metadata.version` 갱신

## 릴리스 이력

- **v0.6.0** (2026-07-30) — `ax-driver-tree` 플러그인 신규 추가 (스킬 1개 + 참조 7종). 공개자료 9레인 병렬 수집 → 시계열 대조·소스 간 충돌 가설 → 공시 세그먼트 덧셈 분해 → 곱셈 분해(검사 5종) → 동어반복·진입장벽 2중 필터 → 승격 드라이버 3~5개. 실측 1회(상장 소비재)로 파이프라인을 완주시키며 발견한 결함 4건을 반영: **서브에이전트 산출물 파일 저장 강제**(최종 응답 의존 금지 — 팬아웃 8개가 전원 빈 응답을 돌려준 사고) · **경로 회사명 네임스페이스**(산출물 덮어쓰기 금지 — 병행 세션 충돌 사고) · **카운트형 항 함정 검사 신설**(`~수` 레버가 후보 8개 중 6개를 동어반복으로 잃음) · **시간 예산 실측 재산정**(30분 → 60분, 산출물 작성 시간이 예산에 없었음)
- **v0.5.1** (2026-07-06) — `docs/` 온보딩·학습 자료 추가 (development-harness 정리 md·html, validated-plan 정리 html, 설계 철학 PHILOSOPHY md·html). 스킬 동작 변경 없음 — 문서 전용
- **v0.5.0** (2026-07-05) — `html-edu-suite` V&V 격상: verification set 신설(`html-core/references/verification-set.md` — VF-01~16 전 산출물 무조건 통과 게이트 + 실패 경로·루프 캡 단일 정본) · pagination·visual-translation 전 산출물 필수화(+P8 페이지 모드 재정의, 기본 인터랙션 9개+P) · validation set 3종 신설(VAL-E·VAL-B2·VAL-B1, learning-audit 소유) · html-explain에도 validation 사이클 의무화(audit 읽기형 모드) · learning-revise 종료 계약 확장(VAL P0급 fail 0) + 마감 humanize 패스. 이식성 처리(절대경로 제거·humanize 자동 강등·`.bak` 제거) 재적용
- **v0.4.0** (2026-07-03) — `html-edu-suite` 플러그인 신규 추가 (스킬 5개: html-explain·html-coach·html-core·learning-audit·learning-revise). 교수설계 학습 아키텍처(T1×4+T2×7)·audit⇄revise 검증 루프 포함. 이식성 처리: 절대경로 제거, humanize-korean 미설치 시 자동 강등
- **v0.3.0** (2026-07-03) — `development-harness` 플러그인 신규 추가 (R1~R6 sizing · Level 0~3 라우팅 · v2.1 룰북). `validated-plan`/`validated-plan-only` 탈OMC — 서브에이전트를 내장 `general-purpose` + 역할 프롬프트로 치환, 순정 Claude Code만으로 동작. ⚠ 아티팩트 경로 변경: `.omc/plans/` → `.claude/plans/`
- **v0.2.0** (2026-04-14) — `srt-qa-pipeline` 플러그인 신규 추가 (스킬 3개 + Python 번들 스크립트)
- **v0.1.0** — 초기 릴리스 (`validated-plan`)
