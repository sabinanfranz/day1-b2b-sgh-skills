# day1-b2b-sgh-skills

Day1 B2B 본부 AX팀에서 사용하는 Claude Code 스킬 배포용 마켓플레이스.

## 설치

Claude Code 세션에서:

```
/plugin marketplace add sabinanfranz/day1-b2b-sgh-skills
/plugin install validated-plan@day1-b2b-sgh-skills
/plugin install srt-qa-pipeline@day1-b2b-sgh-skills
/plugin install development-harness@day1-b2b-sgh-skills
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

## 의존성

- **validated-plan / development-harness**: 순정 Claude Code만으로 동작 — **OMC 불필요** (v0.3.0부터). 서브에이전트 위임은 내장 `general-purpose` 에이전트 + 스킬에 내장된 역할 프롬프트(planner/critic/architect/executor)로 실행된다. development-harness의 Level 3만 validated-plan 플러그인이 필요.
- **srt-qa-pipeline**: Python 3.10+ · Node.js 16+ 필요. OMC 의존성 없음

## 디렉터리 구조

```
day1-b2b-sgh-skills/
├── .claude-plugin/
│   └── marketplace.json
├── README.md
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
    └── srt-qa-pipeline/
        ├── SKILL.md
        └── scripts/
            └── apply_glossary_to_srt.py
```

## 스킬 추가 방법

1. `skills/<skill-name>/SKILL.md` 생성 (frontmatter 포함)
2. `.claude-plugin/marketplace.json`의 `plugins[].skills` 배열에 경로 추가 (또는 새 플러그인 엔트리 추가)
3. 리소스 스크립트가 있다면 `skills/<skill-name>/scripts/` 하위에 배치
4. `metadata.version` 갱신

## 릴리스 이력

- **v0.3.0** (2026-07-03) — `development-harness` 플러그인 신규 추가 (R1~R6 sizing · Level 0~3 라우팅 · v2.1 룰북). `validated-plan`/`validated-plan-only` 탈OMC — 서브에이전트를 내장 `general-purpose` + 역할 프롬프트로 치환, 순정 Claude Code만으로 동작. ⚠ 아티팩트 경로 변경: `.omc/plans/` → `.claude/plans/`
- **v0.2.0** (2026-04-14) — `srt-qa-pipeline` 플러그인 신규 추가 (스킬 3개 + Python 번들 스크립트)
- **v0.1.0** — 초기 릴리스 (`validated-plan`)
