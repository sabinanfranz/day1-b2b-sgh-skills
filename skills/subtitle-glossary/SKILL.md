---
name: subtitle-glossary
description: 1차 전처리된 한국어 강의 자막 MD 파일을 입력받아 Type 1(문맥 오류), Type 2(표기 오류), Type 3(발화 패턴 오류)을 검수하고 그로서리 JSON을 생성하는 스킬. "자막 검수", "그로서리 생성", "type 3 검수", "subtitle glossary", "자막 글로서리" 요청 시 사용. 1차 전처리 MD 파일 경로를 인자로 받는다.
---

# 자막 그로서리 QA 스킬

한국어 강의 자막 MD 파일(1차 전처리 완료)에서 세 유형의 오류를 검출하여 검수용 그로서리 JSON을 생성한다.

## 입력
- 1차 전처리된 MD 파일 (srt-preprocess 스킬 결과물)
- 파일명 패턴: `*_1차 전처리.md`

## 출력
- 같은 폴더에 `{SRT 베이스명}_glossary.json` 생성
  - **SRT 베이스명 도출**: MD 파일명에서 `_1차 전처리.md` 접미사를 제거 (예: `Lv1_Module1-2강_1차본_1차 전처리.md` → `Lv1_Module1-2강_1차본` → `Lv1_Module1-2강_1차본_glossary.json`)
  - 이 규약은 `apply_glossary_to_srt.py` 및 `srt-qa-pipeline` 스킬과 일치해야 함
- 같은 폴더에 `glossary_verify.js` 검증 스크립트 저장

## 오류 3유형 정의

| 유형 | 정의 | 치환 방식 |
|---|---|---|
| **Type 1** 문맥 오류 | 단어 자체는 유효하지만 이 문맥에서만 잘못 쓰임 | 원문 문장 내 치환 (전역 치환 금지) |
| **Type 2** 표기 오류 | 공식명·맞춤법 자체가 틀림 | 전역 치환 가능 |
| **Type 3** 발화 패턴 오류 | 구어 특유의 군더더기·잉여 표현 | 원문 문장 단위 치환 |

---

## 실행 절차

### Step 1: MD 파일 경로 확인 및 전체 읽기

- 사용자가 MD 파일 경로를 인자로 제공했으면 해당 경로 사용
- 인자가 없으면 사용자에게 MD 파일 경로를 질문
- Read 도구로 MD 파일 전체를 한 번에 읽어 메모리에 확보 (라인 단위 판단에 필수)

### Step 2: 교육 주제 요약

MD 전체 내용을 바탕으로 3문장 요약을 작성한다.
- 1문장: 강의의 주제·목적
- 2문장: 주요 내용·근거
- 3문장: 청중에게 전달하는 결론·메시지

### Step 3: AI 툴 추출

MD에서 AI 관련 제품·회사·플랫폼 이름을 모두 추출한다.
- ChatGPT, Gemini, Claude, Hugging Face, EXAONE 계열, OpenAI, Google, Meta, Anthropic 등
- 각 툴이 언급된 라인 번호 기록

### Step 4: Type 2 공식명 웹서치 (병렬)

추출한 AI 툴/회사별로 공식 명칭을 WebSearch로 확인한다.
- 검색 쿼리 예: `"{툴명} official name"`, `"{툴명} 공식 명칭"`
- 웹서치는 **병렬**로 실행 (한 메시지에 여러 WebSearch 호출)
- 검색 결과를 토대로 공식명 vs 원문 표기 비교

### Step 5: Type 1 문맥 오류 탐지

단어 자체는 유효하지만 문맥상 틀린 케이스를 찾는다. 판단 기준:
- 해당 단어가 다른 맥락에서는 쓸 수 있는가? (→ Type 1 후보)
- 문맥상 바로 앞뒤 문장과 의미가 맞는가?
- 전역 치환 시 오탐 위험이 있는가? (→ Type 1 확정)

전형 사례: `빅데이터 → 빅테크`(기업 지칭 문맥), 영문/한글 레지스터 불일치 등

### Step 6: Type 2 표기 오류 탐지

파일 어디서든 항상 틀린 표기를 찾는다. 판단 기준:
- 공식 명칭과 다른 표기 (예: `오픈 AI → OpenAI`)
- 한글 맞춤법 위반 (예: `가르키는 → 가리키는`)
- 관용 표기가 공식명이 아닌 경우 (예: `허깅페이스 → Hugging Face`)

### Step 7: Type 3 발화 패턴 8종 탐지

방법론: 같은 작업 공간에 `type3_methodology_v1.md`가 있으면 참조. 없으면 아래 규칙 사용.

**탐지 규칙 요약**:

| # | 패턴 | 탐지 정규식/키워드 | 교정 방향 |
|---|---|---|---|
| P1 | 이중 인용 | `/(다\|라\|가\|나\|까)라고\s/` | `~다라고 → ~다고`, `~다라는 → ~다는` |
| P2 | 잉여 관형절 | `/(이\|라)고\s*하는\s[가-힣]/`, `/라는\s[것거]/` | `~라고 하는 → ~라는` |
| P3 | -는 것 남용 | `/는\s*것(이다\|입니다\|이죠\|이에요)/` | `~하는 것이다 → ~한다` |
| P4 | 담화표지 | 문장 첫머리 `이제\|자\|뭐\|그\|이게` 2연속 이상 | 중복 삭제 |
| P5 | 접속사 남발 | 3문장 내 같은 접속어 2회 이상 | 2회차 삭제 |
| P6 | 과도 헤지 | `/것\s*같(다\|습니다\|아요)/` + 사실·수치 맥락 | `~입니다`로 단정 |
| P7 | 공손 과잉 | `/도록\s*(하겠\|해)/`, `/말씀을\s드리/` | 축약 (`보도록 하겠습니다 → 보겠습니다`) |
| P8 | 호응·이중피동 | `바뀌어지다\|되어지다`, 조사 누락, 주어-서술어 거리 과다 | 문장 재구성 |

**판단 계층**:
- **L1 Mechanical** (P1, P7): 거의 자동 확정 → `confidence: high`
- **L2 Contextual** (P2, P3, P6, P8): 의도 보존 여부 판단 필요 → `confidence: high/medium`
- **L3 Stylistic** (P4, P5): 빈도 기반 → `confidence: medium`

**원문 보존 원칙**:
- 모든 Type 3 항목은 `original_sentence`를 반드시 포함 (전역 치환 금지)
- 핵심 명제·수치·고유명사 보존 여부 재확인
- 축약률이 원문 대비 60% 미만이면 `confidence: low`
- `~인데요`, `~죠` 같은 친근 종결어는 건드리지 않음 (교육 톤 유지)

### Step 8: 기타 관찰사항 기록

- **중복 라인**: 같은 문장이 연속으로 등장하면 SRT 전사 세그먼트 중복 오류. `notes.other_observations`에 라인 범위와 함께 기록
- **불완전 문장**: 주어·서술어가 없는 단편 문장은 `confidence: low`로 기록

### Step 9: JSON 파일 작성

출력 경로: `{MD 파일과 같은 폴더}/{SRT 베이스명}_glossary.json`
- SRT 베이스명 = MD 파일명에서 `_1차 전처리.md` 접미사 제거
- 예: `Lv1_Module1-2강_1차본_1차 전처리.md` → `Lv1_Module1-2강_1차본_glossary.json`

**JSON 스키마**:

```json
{
  "source_file": "<MD 파일명>",
  "methodology_reference": "<type3_methodology_v1.md 상대경로 또는 생략>",
  "summary": ["<1문장>", "<2문장>", "<3문장>"],
  "ai_tools_mentioned": [
    {
      "name_in_transcript": "<원문 표기>",
      "official_name": "<공식 표기>",
      "vendor": "<제공사>",
      "transcript_lines": [<라인번호 배열>]
    }
  ],
  "glossary": {
    "type1_contextual_errors": {
      "description": "단어 자체는 틀리지 않지만 이 문맥에서만 잘못 쓰인 케이스...",
      "entries": [
        {
          "error_word": "<오기>",
          "correct_word": "<정답>",
          "line": <라인번호>,
          "original_sentence": "<MD 원문 그대로>",
          "corrected_sentence": "<교정 후 문장>",
          "reason": "<판단 근거 1~2문장>"
        }
      ]
    },
    "type2_notation_errors": {
      "description": "표기 자체가 공식 표기·표준어에 어긋나는 케이스...",
      "entries": [
        {
          "error_word": "<오기>",
          "correct_word": "<정답>",
          "line": <라인번호>,
          "reason": "<판단 근거>"
        }
      ]
    },
    "type3_speech_pattern_errors": {
      "description": "음성 전사 특유의 구어 군더더기·잉여 표현...",
      "pattern_legend": {
        "p1": "이중 인용 (~다라고 → ~다고)",
        "p2": "잉여 관형절 (~라고 하는 → ~라는)",
        "p3": "-는 것 남용 (~하는 것이다 → ~한다)",
        "p4": "담화표지 군더더기 (이제/자/뭐 등)",
        "p5": "접속사 남발 (그래서/그리고 반복)",
        "p6": "과도 헤지 (~것 같습니다 남용)",
        "p7": "공손 과잉 (~도록 하겠습니다 → ~겠습니다)",
        "p8": "호응 불일치 / 이중 피동 / 조사 누락"
      },
      "entries": [
        {
          "pattern_category": "p<번호>_<카테고리키>",
          "line": <단일 라인> 또는 "line_range": [<시작>, <끝>],
          "error_phrase": "<구어 패턴>",
          "correct_phrase": "<교정>",
          "original_sentence": "<MD 원문 문장 전체>",
          "corrected_sentence": "<교정 적용 문장>",
          "confidence": "high|medium|low",
          "rationale": "<왜 고쳤는지 1문장>"
        }
      ]
    }
  },
  "notes": {
    "verified_correct": ["<공식명 확인 완료 항목들>"],
    "other_observations": [
      {
        "type": "duplicate_line|incomplete_sentence|...",
        "line_range": [<시작>, <끝>],
        "issue": "<설명>"
      }
    ]
  }
}
```

**중요**:
- `error_word`, `error_phrase`는 반드시 **원문에 그대로 존재**해야 함
- Type 1, Type 3의 `original_sentence`는 MD의 해당 라인(또는 `line_range` 결합)과 **완전 일치**
- 여러 라인에 걸친 문장은 `line_range: [시작, 끝]` 사용

### Step 10: 검증 스크립트 생성 및 실행

MD와 같은 폴더에 `glossary_verify.js`를 생성하고 실행한다. 검증 항목:
1. JSON 파싱 유효성
2. Type 1·3의 `original_sentence`가 MD 원문과 일치
3. 모든 `error_word`/`error_phrase`가 원문에 존재
4. 중복 라인 주장(notes)이 실제와 일치

**검증 스크립트 템플릿**:

```javascript
const fs = require('fs');
const path = require('path');

if (process.argv.length < 4) {
  console.log('사용법: node glossary_verify.js <MD파일> <JSON파일>');
  process.exit(1);
}

const mdPath = process.argv[2];
const jsonPath = process.argv[3];
const md = fs.readFileSync(mdPath, 'utf-8').split('\n');
const j = JSON.parse(fs.readFileSync(jsonPath, 'utf-8'));

function getText(entry) {
  if (entry.line_range) return md.slice(entry.line_range[0]-1, entry.line_range[1]).join(' ');
  return md[entry.line - 1];
}

let fails = 0;

console.log('=== JSON 구조 ===');
console.log('Type1:', j.glossary.type1_contextual_errors.entries.length);
console.log('Type2:', j.glossary.type2_notation_errors.entries.length);
console.log('Type3:', j.glossary.type3_speech_pattern_errors.entries.length);

console.log('\n=== Type1 원문 일치 ===');
for (const e of j.glossary.type1_contextual_errors.entries) {
  const src = getText(e);
  const ok = src.includes(e.error_word) && (e.original_sentence ? src.includes(e.original_sentence.trim()) || e.original_sentence.trim() === src.trim() : true);
  console.log(ok ? 'OK' : 'FAIL', 'L' + (e.line_range ? e.line_range.join('-') : e.line), e.error_word);
  if (!ok) fails++;
}

console.log('\n=== Type2 단어 존재 ===');
for (const e of j.glossary.type2_notation_errors.entries) {
  const src = getText(e);
  const ok = src.includes(e.error_word);
  console.log(ok ? 'OK' : 'FAIL', 'L' + e.line, e.error_word);
  if (!ok) fails++;
}

console.log('\n=== Type3 원문 일치 ===');
for (const e of j.glossary.type3_speech_pattern_errors.entries) {
  const src = getText(e);
  const ok = src.includes(e.error_phrase);
  console.log(ok ? 'OK' : 'FAIL', 'L' + (e.line_range ? e.line_range.join('-') : e.line), e.pattern_category, '|', e.error_phrase);
  if (!ok) fails++;
}

console.log('\n=== 기타 관찰 (중복 라인) ===');
if (j.notes && j.notes.other_observations) {
  for (const obs of j.notes.other_observations) {
    if (obs.type === 'duplicate_line' && obs.line_range) {
      const [a, b] = obs.line_range;
      const same = md[a-1] === md[b-1];
      console.log(same ? 'OK' : 'FAIL', 'L' + a + '-' + b, 'duplicate check');
      if (!same) fails++;
    }
  }
}

console.log('\n총 실패:', fails);
process.exit(fails === 0 ? 0 : 1);
```

실행:
```bash
node glossary_verify.js "<MD 경로>" "<JSON 경로>"
```

### Step 11: 결과 보고

아래 형식으로 보고한다:

```
자막 그로서리 생성 완료

- 입력: {MD 파일명}
- 출력: {JSON 파일명}
- Type 1 (문맥 오류): N건
- Type 2 (표기 오류): N건
- Type 3 (발화 패턴): N건
  - P1 이중인용: N
  - P2 잉여관형절: N
  - P3 -는 것 남용: N
  - P4 담화표지: N
  - P5 접속사 남발: N
  - P6 과도 헤지: N
  - P7 공손 과잉: N
  - P8 호응 불일치: N
- 기타 관찰: N건
- 검증: {PASS|FAIL}
```

---

## 주의사항

1. **원문 보존**: `error_word`, `error_phrase`, `original_sentence`는 반드시 MD 원문과 완전 일치. 띄어쓰기·구두점까지 동일해야 함
2. **판단 근거 필수**: Type 1·3은 모든 엔트리에 `reason` 또는 `rationale` 포함
3. **병렬 웹서치**: Step 4의 AI 툴 공식명 확인은 반드시 병렬로 (속도·API 효율)
4. **교육 톤 유지**: `~인데요`, `~죠` 같은 친근 종결어는 Type 3에서 제거하지 않음
5. **중복 금지**: Type 1과 Type 2의 대상이 겹치지 않도록 — 한 오류는 한 유형에만 귀속
6. **확신도 보수적**: Type 3에서 의도 보존 여부가 애매하면 `confidence: medium` 이하로 내림
