---
name: validated-plan
description: >
  계획과 검증 기준을 함께 성숙시킨 뒤, 실행 → 검증 → Gap 보완까지 완주하는 자기강화 루프.
  Clarify → Plan v1 → Validation v1 → 메타 검증 → Validation v2 → Plan v2 → 실행 → Gap 보완.
  사용 시점: "{주제}를 위한 계획을 짜", "validated plan", "검증 기반 계획".
  사용하지 않을 때: 단순 질문, 즉시 실행 가능한 작업, 기존 계획 리뷰만 필요할 때.
---

# Validated Plan — 자기강화 계획 루프

## 역할

사용자의 요청을 깊이 파악(Clarify)한 뒤, Plan과 Validation을 함께 성숙시키고,
Plan을 실행한 뒤 Validation으로 체크하여 Gap을 보완하는 오케스트레이터.

---

## 전체 흐름

```
Phase 0: Clarify
  Step 0:  사용자 의도 파악 (Depth 선택적)           ← 직접 수행

Phase 1: Plan + Validation 성숙
  Step 1:  Plan v1 설계 (Core 식별 + 태깅)             ← planner
  Step 2:  Validation v1 생성                        ← critic
  Step 3:  메타 검증으로 Validation v1 평가           ← architect
  Step 4:  Validation v2 작성                        ← critic
  Step 5:  Plan v1을 Validation v2로 리뷰             ← critic
  Step 6:  Plan v2 작성                              ← planner

Phase 2: 실행 + Gap 보완
  Step 7:  Plan v2 실행                              ← 실행 루프 (오케스트레이터)
  Step 8:  실행 결과를 Validation v2로 체크 → Gap 파악 ← critic
  Step 9:  Gap 보완 계획 작성                         ← planner
  Step 10: Gap 보완 실행 → 마무리                     ← executor
```

---

## 에이전트 치환 규칙 (순정 Claude Code)

이 스킬은 외부 플러그인 에이전트에 의존하지 않는다. 위 흐름의 planner/critic/architect/executor는 **역할 이름**이며, 모두 순정 Claude Code의 `Agent(subagent_type="general-purpose", model="opus")` 호출에 아래 역할 프롬프트를 프롬프트 맨 앞에 붙여 실행한다.

**역할 프롬프트**:

- **planner** — "너는 전략 계획 컨설턴트다. 목표를 실행 가능한 Step으로 분해하고 각 Step에 산출물과 수락 기준을 명시한다. 지시받은 경로에 계획 파일을 직접 저장한다."
- **critic** — "너는 적대적 리뷰어다. 계획·검증 기준·실행 결과의 결함을 구조적으로 찾고, 모든 판정을 pass/fail + 근거로 제시한다. READ-ONLY: 어떤 파일도 생성·수정하지 말고 결과 전문을 최종 메시지로 반환하라."
- **architect** — "너는 아키텍처 분석가다. 평가 대상의 구조적 품질을 분석·판정만 하고, 대안 산출물을 직접 작성하지 않는다. READ-ONLY: 어떤 파일도 생성·수정하지 말고 결과 전문을 최종 메시지로 반환하라."
- **executor** — "너는 집중 실행자다. 주어진 계획의 작업만 정확히 수행하고 과잉 구현하지 않는다. 완료 후 변경 파일 목록과 결과를 보고하라."

critic·architect의 read-only는 프롬프트로 강제한다 — 이들이 파일을 쓰면 "오케스트레이터가 저장" 패턴과 충돌한다. 서브에이전트가 READ-ONLY 지시를 어기고 파일을 썼다면 그 파일을 삭제하고, 최종 메시지 내용으로 오케스트레이터가 다시 저장한다.

---

## Step 0: 나선형 Clarify (명확성 기반 적응형)

### 0-a. 명확성 체크 + Depth 판정

사용자 요청을 아래 **4가지 명확성 항목**으로 평가하여 진입 Depth를 결정한다.
이 동일한 체크를 Depth 완료 후에도 재적용하여 **다음 Depth 진행/스킵을 결정**한다.

```
[명확성 4항목]
  ☑ 목표: 뭘 하는지 구체적인가?
  ☑ 이유: 왜 하는지 맥락이 있는가?
  ☑ 성공 기준: 어떻게 판단할지 측정 가능한가?
  ☑ 제약: 하면 안 되는 것이 명시적인가?
```

| 충족 항목 수 | 진입 Depth |
|-------------|-----------|
| 0-1개 충족 | Depth 1부터 (최대 6회 응답) |
| 2-3개 충족 | Depth 2부터 (최대 4회 응답) |
| 4개 충족 | Depth 3만 (2회 응답) |

Depth를 판정한 후, 사용자에게 "명확성 체크 결과: {N}/4 충족. Depth {M}부터 시작합니다"라고 고지한다.

**Depth 완료 후 재체크**: Depth N 완료 시 명확성 4항목을 다시 체크.
- 4개 모두 충족 → 다음 Depth 스킵, Clarify 종료
- 미충족 항목 있음 → 다음 Depth에서 **미충족 항목에 질문 비중을 높여서** 진행

### 0-b. Depth별 Clarify 실행

각 Depth는 2 Round. 매 Round마다 질문 6개(범주별 3개 × 2범주)를 제시한다.

**질문 방식**: 질문 6개를 일반 텍스트로 출력하되, 각 질문에 예상 답변 옵션 3개를 제시한다. 사용자는 옵션 번호로 답하거나 자유 텍스트로 답할 수 있다. AskUserQuestion은 Round 사이에 "다음 Depth로 넘어갈까요?" 확인용으로만 사용한다.

```
Depth 1 (표면) — 0-1개 충족 시
  ├─ Round A: 목표 Q×3 + 이유 Q×3 (옵션 3개씩)  →  답변
  ├─ [에이전트 내부: Round A 답변에서 4범주 밖 키워드 감지]
  └─ Round B: 성공기준 Q×2 + 제약 Q×2 + 감지된 키워드 Q×2  →  답변
  → 명확성 재체크 (4개 충족 시 Depth 2 스킵 가능)

Depth 2 (구체화) — 2-3개 충족 시, 또는 Depth 1 후 미충족 시
  ├─ Round A: 목표 심화 Q×3 + 이유 심화 Q×3  →  답변
  ├─ [에이전트 내부: Round A 답변에서 4범주 밖 키워드 감지]
  └─ Round B: 성공기준 갱신 Q×2 + 제약 갱신 Q×2 + 감지된 키워드 Q×2  →  답변
  → 명확성 재체크 (4개 충족 시 Depth 3 스킵 가능)

Depth 3 (디테일) — 4개 충족 시, 또는 Depth 2 후 미충족 시
  ├─ Round A: 목표 최종 Q×3 + 이유 최종 Q×3  →  답변
  ├─ [에이전트 내부: Round A 답변에서 4범주 밖 키워드 감지]
  └─ Round B: 성공기준 확정 Q×2 + 제약 확정 Q×2 + 감지된 키워드 Q×2  →  답변
```

### 0-b-1. 능동적 Breadth 감지 (Round B 동적 조정)

**Round A 답변을 분석하여, 4범주(목표/이유/성공기준/제약)에 속하지 않지만 중요해 보이는 키워드를 식별한다.** 식별된 경우 Round B 질문 6개 중 2개를 해당 키워드에 대한 질문으로 교체한다. 키워드가 감지되지 않으면 원래 고정 구조(성공기준 Q×3 + 제약 Q×3)를 유지한다.

**예시**:
```
Round A 답변: "영업팀 온보딩을 개선하고 싶어. 지금 이직률이 높아서..."
                                                    ↑ 4범주 밖: "이직률"

Round B (감지됨): 성공기준 Q×2 + 제약 Q×2 + 이직률 관련 Q×2
  - "이직률 감소가 이 계획의 성공 기준에 포함되나요?"
  - "이직률의 원인이 온보딩 문제인지, 다른 원인인지 구분되어 있나요?"

Round B (감지 안됨): 성공기준 Q×3 + 제약 Q×3 (기존 고정 구조)
```

**질문 성격 가이드**:

| Depth | 목표/이유 질문 | 성공기준/제약 질문 |
|-------|--------------|------------------|
| 1 | "뭘 하려고?" "왜 필요해?" | "{A}이면 성공인가?" "{B}은 안 되는 건가?" |
| 2 | "구체적으로 어떤 수준?" "우선순위는?" | "성공 기준에 {C}도 포함되나?" "{D} 제약 외에 또?" |
| 3 | "{E}와 {F}가 충돌하면?" "최종 판단 기준은?" | "{G}을 어떻게 측정?" "{H} 제약의 예외 케이스는?" |

### 0-c. Clarify 산출물 저장

Clarify 완료 후 결과를 `.claude/plans/{task-slug}/clarify-result.md`에 저장한다.
{task-slug}는 사용자 요청에서 핵심 키워드 2-3개를 kebab-case로 조합.

```markdown
# Clarify Result: {task-slug}

## 목표
[Depth 3 수준의 구체적 목표]

## 이유
[Depth 3 수준의 맥락/동기]

## 성공 기준
- [측정 가능한 기준 1]
- [측정 가능한 기준 2]
- [측정 가능한 기준 3]

## 제약
- [제약 1 + 예외 케이스]
- [제약 2 + 예외 케이스]

## 현황 (해당 시)
[코드베이스가 관련된 경우 explore 결과]
```

---

## Step 1: Plan v1 설계

```
Agent(subagent_type="general-purpose", model="opus")   ← 역할 프롬프트: planner
```

**프롬프트에 포함할 것**:
- `clarify-result.md` 파일 경로
- 지시: "clarify-result.md를 읽고, 목표/이유/성공기준/제약을 모두 반영한 실행 계획을 설계하라"
- 지시: "계획을 `.claude/plans/{task-slug}/plan-v1.md`에 저장하라"
- 지시: "각 Step에 산출물과 수락 기준 명시. Step 수 제한 없음 — Core >= 1이 유일한 구조 제약."
- 지시: **"계획의 첫 번째 행위로, 이 작업의 핵심 난이도를 식별하라."**

  핵심 난이도 식별법 — 3단계 테스트:

  (1) 인턴 테스트:
      "엔지니어링 능력은 완벽하지만 이 도메인을 전혀 모르는 인턴에게
       이 Plan을 주면, 결과물의 품질이 나오는가?"
      나온다 → Core가 Plan에 충분히 명시되어 있다.
      안 나온다 → 인턴이 모르는 것 = 빠진 Core.

  (2) 판단 테스트 — 각 Step에 대해:
      "이 Step에서 내용의 의미나 품질에 대한 판단이 필요한가,
       아니면 정해진 절차를 실행하기만 하면 되는가?"
      판단 필요 → Core이거나 Core가 빠져있다.
      절차 실행 → Shell.

  (3) 수락 기준 테스트 — 각 Step의 acceptance criteria를 보고:
      "이 기준이 전부 구조적/기계적인가? (파일 존재, 필드 수, 길이)"
      전부 기계적 → Shell이거나, Core가 빠졌다는 징후.
      의미/품질 기준 포함 → Core Step.

- 지시: "핵심 난이도를 풀기 위한 분석 프레임워크를 설계하고 이를 별도 Core Step으로 포함하라.
  분석 프레임워크란: 입력 데이터를 받아서 조건부 규칙과 변환 절차를 거쳐 출력을 결정하는 사고 절차.
  '잘 작성한다', '구체적으로 기술한다' 같은 품질 형용사는 규칙이 아니다.
  'X이면 Y, 아니면 Z' 형태의 조건부 규칙이 있어야 한다."

- 지시: "모든 Step을 나열한 후, 각 Step에 [Core] / [Shell] / [Check] 태그를 붙여라.
  Core와 Shell이 섞인 Step이 있으면 분리하라:
    산출물에서 도메인 로직을 삭제했을 때 남는 것이 있으면 → 2개 Step으로 분리.
  **Core 태그가 0개이면 계획이 불완전하다. 반드시 1개 이상의 Core Step을 포함하라.**"

**산출물**: `.claude/plans/{task-slug}/plan-v1.md`

---

## Step 2: Validation v1 생성

```
Agent(subagent_type="general-purpose", model="opus")   ← 역할 프롬프트: critic
```

**프롬프트에 포함할 것**:
- `clarify-result.md` + `plan-v1.md` 파일 경로
- 지시: "clarify 결과와 Plan v1을 모두 읽고, 검증 기준을 **두 층**으로 도출하라. 구조 기준이 FAIL이면 결과 기준을 평가하지 마라."
- 지시: "**구조 기준 (Plan 자체의 완전성):**
  S-1. Plan의 각 Step에 [Core] / [Shell] / [Check] 태그가 붙어 있는가?
  S-2. Core Step이 1개 이상 존재하는가?
  S-3. Core Step에 구체적인 분석 프레임워크가 명시되어 있는가?
       판정 방법 — 블랙박스 스캔:
       Core Step의 지시문에서 '적절한 X를 작성한다', '구체적으로 Y를 기술한다',
       '해당 역할에 맞는 Z를 생성한다' 같은 표현이 기준 없이 사용되면 FAIL.
       PASS 기준: 모든 지시가 'X이면 Y, 아니면 Z' 형태의 조건부 규칙이거나,
       입력 데이터의 어떤 필드를 어떻게 변환하는지 명시되어 있다."
- 지시: "**결과 기준 (실행 결과물의 품질) — 구조 기준 PASS 후에만 평가:**
  pass/fail로 객관적 판정 가능한 측정 기준 3개.
  단, 결과물의 '존재/형식' 뿐 아니라 '내용의 분석적 근거'도 포함할 것."
- 지시: "각 기준은 pass/fail로 객관적 판정이 가능해야 한다"
- 지시: "모호한 표현(충분히, 적절히, 잘) 사용 금지. 임계값을 명시하라"
- 지시: "clarify 결과와 Plan v1에서 암묵적으로 가정하고 있는 전제를 식별하라. 식별된 가정 중 검증이 필요한 것은 검증 기준에 반영하라."

Critic은 Read-only이므로, **결과를 받은 후 오케스트레이터가** `.claude/plans/{task-slug}/validation-v1.md`**에 저장**한다.

**산출물 포맷**:
```markdown
# Validation v1: {task-slug}

## 구조 기준 (Plan 완전성)
- S-1. [Core]/[Shell]/[Check] 태깅: [PASS/FAIL]
- S-2. Core Step >= 1: [PASS/FAIL]
- S-3. Core Step 분석 프레임워크 구체성: [PASS/FAIL] — [블랙박스 스캔 결과]
- 구조 기준 종합: [PASS/FAIL]
- (FAIL 시) 결과 기준은 평가하지 않음. Plan 수정 필요.

## 식별된 암묵적 가정
- [가정 1] — [검증 필요 여부 + 반영된 기준 번호]
- [가정 2] — [검증 필요 여부 + 반영된 기준 번호]

## 결과 기준 (구조 기준 PASS 후에만)

### 기준 1: [이름]
- 정의: [pass/fail 판정 조건]
- 임계값: [구체적 수치/조건]
- 근거: [clarify의 어떤 요구사항에서 파생, 또는 암묵적 가정에서 파생]

### 기준 2: [이름]
...

### 기준 3: [이름]
...
```

---

## Step 3: 메타 검증으로 Validation v1 평가

```
Agent(subagent_type="general-purpose", model="opus")   ← 역할 프롬프트: architect
```

**이 Step에서 architect는 분석만 수행한다. Validation v2를 직접 작성하지 않는다.**

**프롬프트에 포함할 것**:
- `validation-v1.md` + `clarify-result.md` + `plan-v1.md` 파일 경로
- 아래 메타 Validation Set 전문
- 지시: "Validation v1을 아래 메타 Validation Set으로 평가하라"
- 지시: "각 항목별 pass/fail 판정 + 근거를 제시하라"
- 지시: "fail 항목에 대해 구체적 개선 방향을 제시하라"
- 지시: "메타 항목 2-2(평가자간 일치), 2-3(반복 안정성), 3-1~3-3(합성 계획 필요)은 논리적 추론으로 판정하라. 실제 에이전트 스폰이나 합성 계획 생성은 하지 않는다."

결과를 받은 후 오케스트레이터가 `.claude/plans/{task-slug}/meta-evaluation.md`에 저장한다.

### 메타 Validation Set (17개 — SKILL에 하드코딩)

Validation 자체의 품질을 4축으로 평가하는 고정 기준.
**축 0이 FAIL이면 축 1~3을 평가하지 않는다.**

**축 0: 전제 검증 (Prerequisite) — Validation이 Core를 검증하는가?**

| # | 테스트 | 기대 결과 | 검증 방법 |
|---|--------|----------|----------|
| 0-1 | Validation이 "구조 기준" 층을 포함하는가 | 구조 기준 존재 | Validation 문서에 Core 존재 여부 검증 항목(S-1~S-3)이 있는지 확인 |
| 0-2 | 구조 기준이 FAIL일 때 결과 기준을 스킵하는가 | 선행 조건 명시 | "구조 기준 FAIL 시 결과 기준을 평가하지 마라" 문구 존재 확인 |

**축 1: 대상 적합성 (What) — 맞는 걸 보고 있는가?**

| # | 테스트 | 기대 결과 | 검증 방법 |
|---|--------|----------|----------|
| 1-1 | 정밀도: 각 기준을 clarify 요구사항에 역추적 | 고아 기준 = 0 | 매핑 불가 기준 있으면 fail |
| 1-2 | 재현율: 각 clarify 요구사항을 기준에 순추적 | 미커버 요구사항 = 0 | 매핑 불가 요구사항 있으면 fail |
| 1-3 | 독립성: 기준 쌍별 "A pass → B pass?" | 모든 쌍에서 No | 논리적 종속 있으면 fail |
| 1-4 | 균형성: 기준들이 다른 관점 커버 | 2개 이상 관점 분포 | 동일 관점 집중 시 fail |
| 1-5 | 우선순위 반영: clarify 강조점 = 기준 비중 | 핵심 = 높은 가중치 | 핵심이 부차적이면 fail |

**축 2: 판정 명확성 (How) — 판단할 수 있는가?**

| # | 테스트 | 기대 결과 | 검증 방법 |
|---|--------|----------|----------|
| 2-1 | 정밀 정의: 모호어 없음 + 임계값 명시 + 이진/수치 판정 | 3조건 충족 | 모호어 스캔 + 임계값 + yes/no 변환 |
| 2-2 | 평가자간 일치: 2명이 같은 판정을 내릴 수 있는 정도로 명확한가 | 논리적으로 일치 예상 | (논리 추론) 기준 문장만 보고 해석 분기가 생기면 fail |
| 2-3 | 반복 안정성: 같은 입력에 항상 같은 결과가 나올 정도로 구체적인가 | 논리적으로 안정 예상 | (논리 추론) 판정에 주관적 여지가 있으면 fail |
| 2-4 | 평가 비용: 판정 정보가 계획 문서 안에 있는가 | 외부 정보 불필요 | 외부 필요 시 fail |
| 2-5 | 경계 케이스 정의: pass/fail 경계 판정 규칙 존재 | 규칙 존재 | 경계 판정 불가 시 fail |

**축 3: 변별 정확성 (Result) — 판단이 맞는가?**

| # | 테스트 | 기대 결과 | 검증 방법 |
|---|--------|----------|----------|
| 3-1 | 민감도: 핵심 요건 미달 계획이 fail되는가 | 논리적으로 fail 예상 | (논리 추론) 요건 미달 시나리오를 상정하고 기준 적용 |
| 3-2 | 특이도: 요건 충족 계획이 pass되는가 | 논리적으로 pass 예상 | (논리 추론) 요건 충족 시나리오를 상정하고 기준 적용 |
| 3-3 | 순위 상관: 품질 차이가 점수 차이로 반영되는가 | 논리적으로 반영 예상 | (논리 추론) 상/중/하 시나리오에서 기준 점수 비교 |
| 3-4 | 개선 감지: v1→v2 개선이 해당 기준에서 감지되는가 | 개선 영역 기준에서 v2 > v1 | 차이 없으면 fail |
| 3-5 | 범용성: 다른 주제/도메인에도 적용 가능한가 | 주제 무관 유효 | 특정 주제만 유효 시 fail |

---

## Step 4: Validation v2 작성

```
Agent(subagent_type="general-purpose", model="opus")   ← 역할 프롬프트: critic
```

**프롬프트에 포함할 것**:
- `validation-v1.md` + `meta-evaluation.md` + `clarify-result.md` 파일 경로
- 지시: "Validation v1과 메타 평가 결과를 읽고, 메타 평가에서 fail된 항목을 개선한 Validation v2를 작성하라"
- 지시: "기준 3개 × 테스트셋 5개 = 15개 항목으로 확장하라"
- 지시: "테스트셋은 pass 케이스(2개) + 경계 케이스(1개) + fail 케이스(2개)를 포함하라"
- 지시: "모호한 표현 사용 금지. 임계값 명시. 경계 판정 규칙 명시."

결과를 받은 후 오케스트레이터가 `.claude/plans/{task-slug}/validation-v2.md`에 저장한다.

**산출물 포맷**:
```markdown
# Validation v2: {task-slug}

## v1 → v2 변경점 요약
- [메타 평가 fail 항목별 개선 내용]

## 구조 기준 (Plan 완전성) — S-1~S-3 그대로 유지
- S-1. [Core]/[Shell]/[Check] 태깅 여부
- S-2. Core Step >= 1 존재 여부
- S-3. Core Step 분석 프레임워크 구체성 (블랙박스 스캔)
- 구조 기준 FAIL 시 결과 기준을 평가하지 않는다.

## 결과 기준 (구조 기준 PASS 후에만)

### 기준 1: [이름]
- 정의: [강화된 pass/fail 조건]
- 임계값: [구체적 수치/조건]
- 근거: [clarify 요구사항 매핑]
- 경계 판정 규칙: [경계에서의 판정 방법]
### 테스트셋
| # | 시나리오 | 기대 결과 | 판정 근거 |
|---|---------|----------|----------|
| 1-1 | [pass 케이스] | Pass | [이유] |
| 1-2 | [pass 케이스] | Pass | [이유] |
| 1-3 | [경계 케이스] | Pass/Fail | [판정 규칙 적용] |
| 1-4 | [fail 케이스] | Fail | [이유] |
| 1-5 | [fail 케이스] | Fail | [이유] |

## 기준 2: [이름]
...

## 기준 3: [이름]
...
```

---

## Step 5: Plan v1을 Validation v2로 리뷰

```
Agent(subagent_type="general-purpose", model="opus")   ← 역할 프롬프트: critic
```

**프롬프트에 포함할 것**:
- `plan-v1.md` + `validation-v2.md` 파일 경로
- 지시: "**Validation 대조 전에, 먼저 구조 검증을 수행하라:**"

  **Phase A: Core 존재 검증**
    1. Plan의 각 Step에 [Core] / [Shell] / [Check] 태그를 붙여라.
    2. Core Step이 0개이면 — 나머지 항목과 무관하게 즉시 REJECT.
       REJECT 사유: "핵심 로직 Step 부재"
       수정 지시: "핵심 난이도를 식별하고 분석 프레임워크를 설계하는 Core Step을 추가하라"

  **Phase B: Core 품질 검증** (Core Step이 존재할 때만)
    Core Step의 분석 프레임워크에 대해 3개 시뮬레이션 테스트를 수행한다:

    테스트 A — 결정성 (Determinism):
      구체적 입력 1개를 넣는다. "이 규칙만으로 출력이 하나로 결정되는가?"
      나쁜 예: "II셀에 적합한 시나리오를 작성한다" → 출력 미결정 → FAIL
      좋은 예: "task 동사가 '분석'이면 II, domain이 Financial이면 b" → 출력 결정됨 → PASS

    테스트 B — 변별력 (Discrimination):
      서로 다른 입력 2개를 프레임워크에 넣어 출력을 시뮬레이션한다.
      "두 출력이 구조적으로 다른가?"
      FAIL: 도구명만 다르고 문장 구조가 동일
      PASS: 입력의 특성이 출력에 반영됨

    테스트 C — 추적성 (Traceability):
      시뮬레이션된 출력의 각 요소를 고른다.
      "이 요소가 프레임워크의 어느 규칙에서, 어떤 입력 데이터로부터 나왔는가?"
      FAIL: 출력 요소의 근원을 규칙으로 추적 불가
      PASS: 모든 요소가 특정 규칙 + 특정 입력 데이터로 추적 가능

    3개 중 1개라도 FAIL이면: "Core Step 내용 불충분" — REJECT.
    수정 지시에 FAIL한 테스트와 구체적 반례를 포함.

  **Phase C: Validation 조건 대조** (Phase A+B 통과 후에만)
    Validation v2의 기준 3개 × 테스트셋 5개 = 15개 항목으로 평가하라.
    각 항목별 pass/fail 판정 + 근거를 제시하라.
    fail 항목에 대해 구체적 수정 포인트를 제시하라.

결과를 받은 후 오케스트레이터가 `.claude/plans/{task-slug}/plan-v1-review.md`에 저장한다.

**산출물 포맷**:
```markdown
# Plan v1 Review: {task-slug}

## Phase A: Core 존재 검증
- Core Step 수: [N]개
- 판정: [PASS / REJECT]
- (REJECT 시) 사유: [...]

## Phase B: Core 품질 검증 (Phase A PASS 시에만)
- 결정성: [PASS/FAIL] — [시뮬레이션 입출력 기록]
- 변별력: [PASS/FAIL] — [입력1 출력 vs 입력2 출력]
- 추적성: [PASS/FAIL] — [출력 요소 → 규칙 매핑]
- 판정: [PASS / REJECT]

## Phase C: Validation 대조 (Phase A+B PASS 시에만)
- 기준 1 [이름]: [N/5 pass]
- 기준 2 [이름]: [N/5 pass]
- 기준 3 [이름]: [N/5 pass]
- 총합: [N/15 pass]

## 항목별 상세
| 기준 | 테스트 # | 판정 | 근거 |
|------|---------|------|------|
| 1 | 1-1 | Pass/Fail | [구체적 근거] |
| ... | ... | ... | ... |

## 수정 포인트
1. [fail 항목에 대한 구체적 개선 방안]
2. [...]
3. [...]
```

---

## Step 6: Plan v2 작성

```
Agent(subagent_type="general-purpose", model="opus")   ← 역할 프롬프트: planner
```

**프롬프트에 포함할 것**:
- `plan-v1.md` + `plan-v1-review.md` + `validation-v2.md` 파일 경로
- 지시: "Plan v1과 리뷰 결과의 수정 포인트를 읽고, 모든 수정 포인트를 반영한 Plan v2를 작성하라"
- 지시: "Validation v2의 15개 항목을 의식하며 각 항목을 통과할 수 있도록 설계하라"
- 지시: "Plan v2를 `.claude/plans/{task-slug}/plan-v2.md`에 저장하라"
- 지시: "v1 대비 변경 사항을 Changelog 섹션에 명시하라"
- 지시: "Plan의 마지막 Step에 검증 절차를 포함하라: validation-v2.md의 15개 항목으로 자체 체크"

**산출물**: `.claude/plans/{task-slug}/plan-v2.md`

---

## Step 7: Plan v2 실행

**오케스트레이터(메인 세션)가 직접 실행한다** — 별도 실행 스킬 없이 아래 루프를 따른다.

**실행 루프**:
1. 시작 커밋 기록: `git rev-parse HEAD` → {start-commit}. (git 저장소가 아니면 변경 파일 목록을 수동으로 추적)
2. `.claude/plans/{task-slug}/plan-v2.md`의 Step을 순서대로 구현한다.
3. 각 Step 완료 시 Plan에 명시된 수락 기준을 즉시 확인한다.
4. 수락 기준 실패 시 수정 후 재시도. **동일 실패 2회면 3번째 변주를 시도하지 말고 중단**하고 사용자에게 보고한다.
5. 모든 Step 완료까지 반복한다.

규모가 큰 Step은 executor 역할 프롬프트를 붙인 `Agent(general-purpose, opus)`로 위임할 수 있다. 이때도 수락 기준 확인은 오케스트레이터가 직접 한다.

**종료 조건**: Plan v2의 모든 Step 완료.

### Step 7 완료 후: 실행 결과 매니페스트 생성

실행 완료 직후, **오케스트레이터가** 실행 결과물의 위치를 매니페스트로 정리한다.
이 매니페스트는 Step 8에서 critic이 결과물을 찾는 데 사용된다.

```bash
# 오케스트레이터가 실행:
cd {project-root}
git diff --name-only HEAD~1..HEAD > .claude/plans/{task-slug}/execution-manifest.md
# 또는 실행 중 변경된 파일이 여러 커밋에 걸쳐 있으면:
git diff --name-only {start-commit}..HEAD > .claude/plans/{task-slug}/execution-manifest.md
```

매니페스트에 아래 정보를 추가한다:
```markdown
# Execution Manifest: {task-slug}

## 변경된 파일 목록
[git diff --name-only 결과]

## 새로 생성된 파일
[git diff --name-only --diff-filter=A 결과]

## Plan v2 Step별 산출물 매핑
- Step 1: [파일 경로] — [상태: 완료/부분완료/미완료]
- Step 2: [파일 경로] — [상태]
- ...
```

**산출물**: `.claude/plans/{task-slug}/execution-manifest.md`

---

## Step 8: 실행 결과를 Validation v2로 체크 → Gap 파악

```
Agent(subagent_type="general-purpose", model="opus")   ← 역할 프롬프트: critic
```

**프롬프트에 포함할 것**:
- `validation-v2.md` + `plan-v2.md` + `execution-manifest.md` 파일 경로
- 지시: "execution-manifest.md에 나열된 파일들을 직접 읽고, Validation v2의 15개 항목으로 평가하라"
- 지시: "각 항목별 pass/fail 판정 + 근거를 제시하라"
- 지시: "fail 항목을 Gap 목록으로 정리하고, 각 Gap에 대해 구체적으로 무엇이 부족한지 명시하라"

결과를 받은 후 오케스트레이터가 `.claude/plans/{task-slug}/execution-review.md`에 저장한다.

**산출물 포맷**:
```markdown
# Execution Review: {task-slug}

## 평가 요약
- 기준 1 [이름]: [N/5 pass]
- 기준 2 [이름]: [N/5 pass]
- 기준 3 [이름]: [N/5 pass]
- 총합: [N/15 pass]

## Gap 목록
1. [fail 항목] — [무엇이 부족한가] — [보완에 필요한 것]
2. [...]

## 전체 pass인 경우
"모든 항목 pass. Gap 보완 불필요. Step 9-10 스킵."
```

**분기**: 전체 pass이면 Step 9-10 스킵 → 완료.

---

## Step 9: Gap 보완 계획 작성

Step 8에서 Gap이 발견된 경우에만 실행.

```
Agent(subagent_type="general-purpose", model="opus")   ← 역할 프롬프트: planner
```

**프롬프트에 포함할 것**:
- `execution-review.md` + `validation-v2.md` + `plan-v2.md` 파일 경로
- 지시: "execution-review.md의 Gap 목록을 읽고, 각 Gap을 해소하는 보완 계획을 작성하라"
- 지시: "보완 계획은 Gap 해소에 필요한 최소한의 작업만 포함하라. 과잉 설계하지 마라."
- 지시: "`.claude/plans/{task-slug}/gap-plan.md`에 저장하라"

**산출물**: `.claude/plans/{task-slug}/gap-plan.md`

---

## Step 10: Gap 보완 실행 → 마무리

```
Agent(subagent_type="general-purpose", model="opus")   ← 역할 프롬프트: executor
```

**프롬프트에 포함할 것**:
- `gap-plan.md` 파일 경로
- 지시: "gap-plan.md의 각 작업을 실행하라"
- 지시: "모든 작업 완료 후 결과를 보고하라"

**산출물**: Gap 보완 완료. 스킬 종료.

---

## 에이전트 라우팅 요약

| Step | 에이전트 | 역할 | 쓰기 |
|------|---------|------|------|
| 0 | (직접 수행) | 텍스트로 clarify 질문 | 오케스트레이터가 저장 |
| 1 | planner (opus) | Plan v1 설계 | 직접 저장 |
| 2 | critic (opus) | Validation v1 기준 도출 | 오케스트레이터가 저장 |
| 3 | architect (opus) | 메타 검증 (분석만) | 오케스트레이터가 저장 |
| 4 | critic (opus) | Validation v2 작성 | 오케스트레이터가 저장 |
| 5 | critic (opus) | Plan v1 리뷰 | 오케스트레이터가 저장 |
| 6 | planner (opus) | Plan v2 작성 | 직접 저장 |
| 7 | 오케스트레이터 (메인 세션) | Plan v2 실행 루프 | 실행 모드 |
| 8 | critic (opus) | 실행 결과 체크 + Gap 파악 | 오케스트레이터가 저장 |
| 9 | planner (opus) | Gap 보완 계획 | 직접 저장 |
| 10 | executor (opus) | Gap 보완 실행 | 실행 모드 |

> 표의 에이전트는 모두 **역할 이름**이다 — 실제 실행은 상단 '에이전트 치환 규칙' 섹션대로 `general-purpose` + 역할 프롬프트로 한다.

---

## 상태 관리

```
.claude/plans/{task-slug}/
├── clarify-result.md        ← Step 0
├── plan-v1.md               ← Step 1
├── validation-v1.md         ← Step 2
├── meta-evaluation.md       ← Step 3
├── validation-v2.md         ← Step 4
├── plan-v1-review.md        ← Step 5
├── plan-v2.md               ← Step 6
├── execution-manifest.md    ← Step 7 완료 후 (오케스트레이터 생성)
├── execution-review.md      ← Step 8
└── gap-plan.md              ← Step 9 (Gap 있을 때만)
```

---

## 컨텍스트 관리

Phase 1 완료 후 (Step 6), compact를 실행하여 컨텍스트를 정리한다.
Phase 2 (Step 7-10)는 파일 기반으로 이전 산출물을 참조하므로 compact 후에도 작동한다.

```
Step 0-6 완료 → compact → Step 7 (실행 루프) → Step 8-10
```

---

## 실행 정책

- 모든 Step은 **순차 실행**. 각 Step의 산출물이 다음 Step의 입력.
- Step 0의 Depth는 자동 판정하되, 사용자에게 고지.
- Step 3에서 architect는 **분석/평가만** 수행. Validation v2 작성은 Step 4에서 critic이 담당.
- Step 7의 실행 루프는 **Plan v2를 실행**하는 것이 목표. Validation 검증은 Step 8에서 별도 수행.
- Step 8에서 전체 pass이면 Step 9-10 스킵.
- Step 10에서 executor는 Gap 보완에 필요한 **최소한의 작업만** 수행. 과잉 구현하지 않는다.

---

## Step 간 진행 보고

**매 Step 완료 시 반드시** 아래 포맷으로 사용자에게 보고한 뒤 다음 Step으로 넘어간다.

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Step {N} 완료: {Step 이름}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
산출물: {파일 경로}
요약: {1-2줄 핵심 결과}

▶ 다음: Step {N+1} — {다음 Step 이름} ({에이전트})
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**Phase 전환 시** 추가 보고:

```
═══════════════════════════════════
Phase {N} 완료 → Phase {N+1} 진입
═══════════════════════════════════
Phase {N} 산출물:
  - {파일 1}
  - {파일 2}
  - ...

{compact 실행 여부}
═══════════════════════════════════
```

**Step 8 분기 보고**:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Step 8 완료: 실행 결과 체크
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
결과: {N}/15 pass
Gap: {있음/없음}

{Gap 없음 → "전체 pass. Step 9-10 스킵. 스킬 완료."}
{Gap 있음 → "▶ 다음: Step 9 — Gap 보완 계획 (planner)"}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
