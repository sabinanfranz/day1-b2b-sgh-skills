---
name: srt-qa-pipeline
description: SRT 자막 파일을 입력받아 1차 전처리(MD) → 그로서리 JSON 생성 → 원본 SRT 자동 교정 → Diff 리포트 MD까지 4단계를 순차 실행하는 오케스트레이션 스킬. "자막 교정 파이프라인", "srt 자동 교정", "srt qa", "자막 검수 파이프라인", "자막 풀 파이프라인", "교정 리포트" 요청 시 사용. SRT 파일 경로를 인자로 받는다.
---

# SRT 자막 QA 파이프라인 스킬 (v2)

SRT 파일 하나를 입력받아 **전처리 → 검수 → 교정 → 리포트** 4단계를 연쇄 실행하여 교정된 SRT와 사람이 검토 가능한 Diff 리포트 MD를 산출한다.

## 파이프라인 개요

```
입력: *.srt
  │
  ▼ Step A) srt-preprocess 스킬
  │     → *_1차 전처리.md
  │
  ▼ Step B) subtitle-glossary 스킬
  │     → *_glossary.json  (Type 1/2/3 + notes)
  │
  ▼ Step C) apply_glossary_to_srt.py
  │     → *_corrected.srt  (교정된 SRT)
  │
  ▼ Step D) generate_diff_report.js
  │     → *_diff_report.md  (타임스탬프·BEFORE·AFTER 비교)
  │
최종 출력: *_corrected.srt + *_diff_report.md
```

## 선행 조건

1. `srt-preprocess` 스킬이 함께 설치되어 있어야 함 (같은 플러그인에 번들)
2. `subtitle-glossary` 스킬이 함께 설치되어 있어야 함 (같은 플러그인에 번들)
3. Python 3.10 이상이 시스템에 설치되어 있어야 함 (`python --version` | `py --version` | `python3 --version` 중 하나로 확인 가능)
4. Node.js 16 이상이 설치되어 있어야 함 (Step D Diff 리포트 생성용)

**번들된 리소스**:
- `<SKILL_BASE>/scripts/apply_glossary_to_srt.py` — 글로서리 교정 적용 Python 스크립트 (플러그인에 번들, 별도 설치 불필요)
- `<SKILL_BASE>`는 Claude Code가 스킬 호출 시 주입하는 "Base directory for this skill: ..." 경로를 기반으로 해석

---

## 실행 절차

### Step 0: 입력 확인 및 경로 해석

- 사용자가 SRT 파일 경로를 인자로 제공했으면 그 경로 사용
- 인자가 없으면 SRT 파일 경로를 질문
- 경로에서 아래 파생 경로를 계산해 둔다:
  - `srt_path`: 입력 SRT
  - `srt_dir`: SRT가 있는 폴더
  - `base_name`: SRT 파일명(확장자 제외)
  - `md_path`: `{srt_dir}/{base_name}_1차 전처리.md` (Step A 결과)
  - `json_path`: `{srt_dir}/{base_name}_glossary.json` (Step B 결과)
  - `corrected_path`: `{srt_dir}/{base_name}_corrected.srt` (Step C 결과)
  - `diff_report_path`: `{srt_dir}/{base_name}_diff_report.md` (Step D 결과)

### Step 1: apply 스크립트 경로 탐색

아래 순서로 `apply_glossary_to_srt.py` 위치를 확인한다. **번들 스크립트 우선**이지만, 사용자가 자신의 커스텀 버전을 `srt_dir` 근처에 둔 경우 그 버전을 우선 사용.

1. **사용자 커스텀 (선택)**: `srt_dir`에서 위로 1단계씩 최대 4단계까지 `apply_glossary_to_srt.py`를 Glob으로 탐색. 발견하면 그 경로 사용 (사용자 오버라이드 허용)
2. **번들 (기본)**: `<SKILL_BASE>/scripts/apply_glossary_to_srt.py` — 본 SKILL.md 호출 시 Claude가 받는 "Base directory for this skill: ..." 경로를 기반으로 조합. 예: `C:/Users/{user}/.claude/plugins/cache/day1-b2b-sgh-skills/skills/srt-qa-pipeline/scripts/apply_glossary_to_srt.py`
3. **Fallback**: 위 두 단계 모두 실패하면 사용자에게 절대 경로를 질문

발견한 경로를 `apply_script_path`로 저장. **하드코딩된 개발자 경로는 사용하지 않음.**

### Step 2: Python 가용성 확인

```bash
python --version
```

실행에 실패하면 `py --version` 또는 `python3 --version`로 대체 시도. 최종적으로도 없으면 사용자에게 Python 설치를 요청하고 중단.

실제 실행 시 쓸 커맨드를 `python_cmd`로 저장 (`python` | `py` | `python3`).

### Step 3: srt-preprocess 스킬 실행

```
Skill("srt-preprocess", args: "<srt_path>")
```

- 완료 후 `md_path`가 생성되었는지 Read로 확인
- 첫 5줄 미리 읽어 정상 여부 체크

### Step 4: subtitle-glossary 스킬 실행

```
Skill("subtitle-glossary", args: "<md_path>")
```

- 완료 후 `json_path`가 생성되었는지 확인하고, Node로 파싱 유효성 간단 검증:
  ```bash
  node -e "JSON.parse(require('fs').readFileSync('<json_path>','utf-8')); console.log('JSON OK');"
  ```

### Step 5: apply_glossary_to_srt.py 실행

```bash
<python_cmd> "<apply_script_path>" "<json_path>" "<srt_path>" "<corrected_path>"
```

- 표준출력을 받아 적용 리포트를 사용자에게 전달
- 종료 코드 0이 아니면 에러 원문을 보여주고 중단

### Step 5.5: Diff 리포트 MD 생성 (NEW)

`srt_dir`에 `generate_diff_report.js`가 없으면 아래 템플릿을 Write로 생성. 있으면 재사용.

**Node.js 스크립트 템플릿** (`generate_diff_report.js`):

```javascript
const fs = require('fs');

function parseSrt(content) {
  content = content.replace(/^\uFEFF/, '').trim();
  return content.split(/\r?\n\r?\n/).map(b => {
    const lines = b.split(/\r?\n/);
    return {
      idx: lines[0],
      tc: lines[1] || '',
      body_raw: lines.slice(2).join('\n'),
      body_text: lines.slice(2).join('\n').replace(/<[^>]+>/g, '')
    };
  });
}

function highlightBefore(text, phrase) {
  if (!text.includes(phrase)) return text;
  return text.replace(phrase, '~~' + phrase + '~~');
}

function highlightAfter(text, phrase) {
  if (!text.includes(phrase)) return text;
  return text.replace(phrase, '**' + phrase + '**');
}

function main() {
  const args = process.argv.slice(2);
  if (args.length < 3) {
    console.error('사용법: node generate_diff_report.js <original.srt> <corrected.srt> <glossary.json> [output.md]');
    process.exit(1);
  }
  const [origPath, corrPath, jsonPath] = args;
  let outPath = args[3];
  if (!outPath) {
    outPath = origPath.replace(/\.srt$/i, '') + '_diff_report.md';
  }
  if (fs.existsSync(outPath)) {
    console.warn('[경고] 기존 리포트 덮어쓰기: ' + outPath);
  }

  const orig = parseSrt(fs.readFileSync(origPath, 'utf-8'));
  const corr = parseSrt(fs.readFileSync(corrPath, 'utf-8'));
  const glossary = JSON.parse(fs.readFileSync(jsonPath, 'utf-8'));
  const legend = (glossary.glossary.type3_speech_pattern_errors || {}).pattern_legend || {};

  const entries = [];

  for (const e of (glossary.glossary.type1_contextual_errors.entries || [])) {
    entries.push({
      type: 'Type 1 문맥 오기',
      line: e.line,
      line_range: null,
      error_phrase: e.error_word,
      correct_phrase: e.correct_word,
      rationale: e.reason || ''
    });
  }

  for (const e of (glossary.glossary.type2_notation_errors.entries || [])) {
    const oldW = e.error_word, newW = e.correct_word;
    for (let i = 0; i < orig.length; i++) {
      if (orig[i].body_text.includes(oldW) && corr[i].body_text.includes(newW) && !corr[i].body_text.includes(oldW)) {
        entries.push({
          type: 'Type 2 표기 오기 (전역)',
          line: i + 1,
          line_range: null,
          error_phrase: oldW,
          correct_phrase: newW,
          rationale: e.reason || ''
        });
      }
    }
  }

  for (const e of (glossary.glossary.type3_speech_pattern_errors.entries || [])) {
    const label = 'Type 3 / ' + (legend[e.pattern_category.slice(0, 2)] || e.pattern_category);
    entries.push({
      type: label,
      line: e.line || null,
      line_range: e.line_range || null,
      error_phrase: e.error_phrase,
      correct_phrase: e.correct_phrase,
      rationale: e.rationale || ''
    });
  }

  const applied = [], missed = [];
  for (const e of entries) {
    const s = e.line_range ? e.line_range[0] : e.line;
    const eL = e.line_range ? e.line_range[1] : e.line;
    let target = null;
    for (let L = s; L <= eL; L++) {
      const i = L - 1;
      if (i < 0 || i >= orig.length) continue;
      if (orig[i].body_text.includes(e.error_phrase)) {
        if (!corr[i].body_text.includes(e.error_phrase) || corr[i].body_text.includes(e.correct_phrase)) {
          target = i;
          break;
        }
      }
    }
    if (target !== null) applied.push({ ...e, blockIdx: target });
    else missed.push(e);
  }
  applied.sort((a, b) => a.blockIdx - b.blockIdx);

  const deletedDupes = [];
  const notes = (glossary.notes && glossary.notes.other_observations) || [];
  for (const n of notes) {
    if (n.type === 'duplicate_line' && n.line_range) {
      deletedDupes.push({ range: n.line_range, issue: n.issue || '' });
    }
  }

  const md = [];
  md.push('# SRT 교정 Diff 리포트');
  md.push('');
  md.push('- **원본 SRT**: `' + origPath + '`');
  md.push('- **교정 SRT**: `' + corrPath + '`');
  md.push('- **그로서리**: `' + jsonPath + '`');
  md.push('- **생성 시각**: ' + new Date().toISOString());
  md.push('');

  md.push('## 요약');
  md.push('');
  const changedBlocks = new Set(applied.map(a => a.blockIdx));
  const t1 = applied.filter(a => a.type.startsWith('Type 1')).length;
  const t2 = applied.filter(a => a.type.startsWith('Type 2')).length;
  const t3 = applied.filter(a => a.type.startsWith('Type 3')).length;
  md.push('- 원본 블록: ' + orig.length + '개');
  md.push('- 교정된 블록(고유): ' + changedBlocks.size + '개');
  md.push('- 기록된 교정 엔트리: ' + applied.length + '건 (Type 1: ' + t1 + ' / Type 2: ' + t2 + ' / Type 3: ' + t3 + ')');
  md.push('- 미적용 엔트리: ' + missed.length + '건');
  md.push('- 삭제된 중복 블록: ' + deletedDupes.length + '건');
  md.push('');

  const counts = {};
  for (const a of applied) counts[a.type] = (counts[a.type] || 0) + 1;
  if (Object.keys(counts).length) {
    md.push('### 유형·패턴별 분포');
    md.push('');
    md.push('| 유형 | 건수 |');
    md.push('| :--- | ---: |');
    for (const [k, v] of Object.entries(counts).sort((a, b) => b[1] - a[1])) {
      md.push('| ' + k + ' | ' + v + ' |');
    }
    md.push('');
  }

  md.push('## 교정 내역');
  md.push('');
  if (!applied.length) {
    md.push('_교정 엔트리 없음_');
    md.push('');
  } else {
    for (let i = 0; i < applied.length; i++) {
      const a = applied[i];
      const b = orig[a.blockIdx];
      const c = corr[a.blockIdx];
      md.push('### [#' + (i + 1) + '] 블록 ' + (a.blockIdx + 1) + ' · `' + b.tc + '` · ' + a.type);
      md.push('');
      md.push('- **변경 어구**: `' + a.error_phrase + '` → `' + a.correct_phrase + '`');
      if (a.rationale) md.push('- **판단 근거**: ' + a.rationale);
      md.push('- **BEFORE**: ' + highlightBefore(b.body_text, a.error_phrase));
      md.push('- **AFTER** : ' + highlightAfter(c.body_text, a.correct_phrase));
      md.push('');
    }
  }

  if (missed.length) {
    md.push('## 미적용 경고');
    md.push('');
    md.push('아래 엔트리는 원본 SRT에서 에러 문구를 찾지 못해 적용되지 않았습니다. 글로서리 JSON의 `error_word`/`error_phrase` 재확인 필요.');
    md.push('');
    md.push('| # | 유형 | 라인 | 변경 어구 |');
    md.push('| ---: | :--- | :--- | :--- |');
    for (let i = 0; i < missed.length; i++) {
      const m = missed[i];
      const lbl = m.line_range ? 'L' + m.line_range[0] + '-' + m.line_range[1] : 'L' + m.line;
      md.push('| ' + (i + 1) + ' | ' + m.type + ' | ' + lbl + ' | `' + m.error_phrase + '` → `' + m.correct_phrase + '` |');
    }
    md.push('');
  }

  if (deletedDupes.length) {
    md.push('## 삭제된 중복 블록');
    md.push('');
    md.push('아래 블록은 `notes.other_observations.duplicate_line` 규칙에 의해 교정 SRT에서 제거되었습니다.');
    md.push('');
    md.push('| 삭제 라인 | 타임스탬프 | 본문 |');
    md.push('| :--- | :--- | :--- |');
    for (const d of deletedDupes) {
      const rm = d.range[1] - 1;
      if (rm >= 0 && rm < orig.length) {
        md.push('| L' + d.range[1] + ' | `' + orig[rm].tc + '` | ' + orig[rm].body_text + ' |');
      }
    }
    md.push('');
  }

  fs.writeFileSync(outPath, md.join('\n'), 'utf-8');
  console.log('완료: ' + outPath);
  console.log('교정 엔트리: ' + applied.length + '건 / 미적용: ' + missed.length + '건 / 중복삭제: ' + deletedDupes.length + '건');
}

main();
```

**실행**:

```bash
node "<srt_dir>/generate_diff_report.js" "<srt_path>" "<corrected_path>" "<json_path>" "<diff_report_path>"
```

- 표준출력 확인 후 `diff_report_path` 파일이 실제로 생성됐는지 확인
- Read로 첫 15줄 미리 확인

### Step 6: 최종 결과 검증

1. `corrected_path`와 `diff_report_path` 두 파일 모두 생성됐는지 확인
2. Read로 교정 SRT 첫 20줄 미리 확인 — 타임코드·본문 구조 무결성
3. 원본 대비 교정 블록 수 차이:
   ```bash
   node -e "
     const fs = require('fs');
     const orig = fs.readFileSync('<srt_path>','utf-8').split(/\r?\n\r?\n/).filter(b=>b.trim()).length;
     const corr = fs.readFileSync('<corrected_path>','utf-8').split(/\r?\n\r?\n/).filter(b=>b.trim()).length;
     console.log('원본 블록:', orig, '교정 블록:', corr, '차이:', orig-corr);
   "
   ```

### Step 7: 결과 보고

아래 형식으로 사용자에게 보고한다:

```
SRT QA 파이프라인 완료

[입력] <srt_path>

[Step A] 1차 전처리
  - 출력: <md_path>
  - 추출 줄 수: N줄

[Step B] 그로서리 검수
  - 출력: <json_path>
  - Type 1 (문맥): N건
  - Type 2 (표기): N건
  - Type 3 (발화): N건
  - 기타 관찰: N건

[Step C] SRT 교정 적용
  - 출력: <corrected_path>
  - Type 2 전역 치환: N곳
  - Type 1 라인 치환: N건 적용 / N건 미발견
  - Type 3 라인 치환: N건 적용 / N건 미발견
  - 중복 라인 제거: N건
  - 원본 블록 X개 → 교정 블록 Y개

[Step D] 교정 Diff 리포트
  - 출력: <diff_report_path>
  - 기록된 교정 엔트리: K건 (한 블록 다중 엔트리 중복 포함)
  - 미적용 경고: N건
  - 삭제된 중복 블록: N건

최종 산출물:
  - <corrected_path>
  - <diff_report_path>
```

---

## 에러 처리

| 실패 지점 | 처리 방식 |
|---|---|
| Step 0 | 인자 없고 사용자 응답도 없으면 중단 |
| Step 1 | apply 스크립트 못 찾으면 사용자에게 절대 경로 질문 |
| Step 2 | Python 없으면 설치 안내 후 중단 |
| Step 3 | md 파일이 생성되지 않았으면 srt-preprocess 로그 확인 후 재시도 1회 |
| Step 4 | JSON 파싱 실패하면 subtitle-glossary 스킬 출력 로그 검토 후 중단 |
| Step 5 | Python 실행 실패하면 에러 원문 전달 — 모든 경로 큰따옴표 감쌀 것 |
| Step 5.5 | Node 스크립트 실행 실패하면 에러 원문 전달. 리포트 없이도 파이프라인 전체를 실패로 간주하진 않지만 경고 노출 |
| Step 6 | 교정 SRT·리포트 MD 중 하나라도 비었거나 블록 수가 부자연스러우면 경고 |

---

## 주의사항

1. **경로 큰따옴표 필수**: 모든 단계에서 경로에 한글·공백이 포함되므로 Bash 호출 시 큰따옴표로 반드시 감쌈
2. **하위 스킬 직렬 실행**: Step 3 → 4 → 5 → 5.5는 **직렬** (앞 단계 산출물이 다음 입력)
3. **중간 산출물 보존**: `*_1차 전처리.md`·`*_glossary.json`·`*_diff_report.md`·`generate_diff_report.js` 모두 삭제하지 않음
4. **덮어쓰기 경고**: `*_corrected.srt` 또는 `*_diff_report.md`가 이미 존재하면 덮어쓰기 시 경고 메시지 1회 노출 (기본 덮어쓰기)
5. **사용자 수정 흐름**: Step 4 완료 후 사용자가 `*_glossary.json`을 직접 수정하고 싶다면 Step 5와 Step 5.5만 재실행하면 됨 — 파이프라인 전체 재호출 불필요
6. **중복 포함**: Step 5.5 리포트는 한 블록에 여러 엔트리가 적용되면 엔트리마다 별도 섹션으로 기록 (요구사항 "중복까지 포함")
