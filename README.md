# day1-b2b-sgh-skills

Day1 B2B 본부 AX팀에서 사용하는 Claude Code 스킬 배포용 마켓플레이스.

## 설치

Claude Code 세션에서:

```
/plugin marketplace add sabinanfranz/day1-b2b-sgh-skills
/plugin install validated-plan@day1-b2b-sgh-skills
```

로컬 경로로 테스트 시:

```
/plugin marketplace add C:\Users\admin\Desktop\B2B\day1-b2b-sgh-skills
/plugin install validated-plan@day1-b2b-sgh-skills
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

## 의존성

내부 스킬이 `planner`, `critic`, `architect`, `ralph`, `executor` 에이전트를 호출합니다.
oh-my-claudecode(OMC) 플러그인이 먼저 설치돼 있어야 정상 동작합니다.

## 디렉터리 구조

```
day1-b2b-sgh-skills/
├── .claude-plugin/
│   └── marketplace.json
├── README.md
└── skills/
    ├── validated-plan/SKILL.md
    └── validated-plan-only/SKILL.md
```

## 스킬 추가 방법

1. `skills/<skill-name>/SKILL.md` 생성 (frontmatter 포함)
2. `.claude-plugin/marketplace.json`의 `plugins[].skills` 배열에 경로 추가 (또는 새 플러그인 엔트리 추가)
3. `metadata.version` 갱신
