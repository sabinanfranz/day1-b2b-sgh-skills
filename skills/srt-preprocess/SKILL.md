---
name: srt-preprocess
description: SRT 자막 파일을 전처리하여 텍스트만 추출하는 스킬. "srt 전처리", "자막 전처리", "자막 텍스트 추출", "srt preprocess", "srt to md" 요청 시 사용. SRT 파일 경로를 인자로 받는다.
---

# SRT 전처리 스킬

SRT 자막 파일에서 순번, 타임코드, HTML 태그를 제거하고 순수 텍스트만 추출하여 MD 파일로 저장한다.

## 실행 절차

### Step 1: SRT 파일 경로 확인

- 사용자가 SRT 파일 경로를 인자로 제공했으면 해당 경로 사용
- 인자가 없으면 사용자에게 SRT 파일 경로를 질문

### Step 2: SRT 구조 확인

- Read 도구로 SRT 파일 초반 20줄을 읽어 구조를 파악한다
- 파악할 내용:
  - 타임코드 형식 (예: `00:00:00,000 --> 00:00:03,937`)
  - HTML/font 태그 존재 여부 (예: `<font color=#000000FF>...</font>`)
  - 빈 줄 구분 패턴
- 파악한 구조를 사용자에게 간단히 보여준다

### Step 3: Node.js 전처리 스크립트 생성 및 실행

SRT 파일과 같은 폴더에 `srt_preprocess.js` 스크립트를 생성한다.

스크립트 요구사항:
- `process.argv[2]`로 SRT 파일 경로를 받는다
- 파일을 읽어 다음을 제거한다:
  - 순번 줄 (숫자만 있는 줄)
  - 타임코드 줄 (`-->` 포함된 줄)
  - HTML 태그 (예: `<font ...>`, `</font>`, `<b>`, `</b>` 등 모든 HTML 태그)
  - 빈 줄
- 남은 텍스트를 줄바꿈으로 연결한다
- 출력 파일명: `{원본파일명(확장자 제외)}_1차 전처리.md`
- 출력 위치: 원본 SRT 파일과 같은 폴더
- 인코딩: UTF-8 (BOM 없이)

Node.js 스크립트 템플릿:

```javascript
const fs = require('fs');
const path = require('path');

function preprocessSrt(srtPath) {
    const content = fs.readFileSync(srtPath, 'utf-8').replace(/^\uFEFF/, '');
    const lines = content.split(/\r?\n/);

    const textLines = [];
    for (let line of lines) {
        line = line.trim();
        // 빈 줄 스킵
        if (!line) continue;
        // 순번 줄 스킵 (숫자만 있는 줄)
        if (/^\d+$/.test(line)) continue;
        // 타임코드 줄 스킵
        if (line.includes('-->')) continue;
        // HTML 태그 제거
        line = line.replace(/<[^>]+>/g, '').trim();
        if (line) textLines.push(line);
    }

    // 출력 파일명 생성
    const base = srtPath.replace(/\.srt$/i, '');
    const outputPath = `${base}_1차 전처리.md`;

    fs.writeFileSync(outputPath, textLines.join('\n') + '\n', 'utf-8');

    console.log(`완료: ${outputPath}`);
    console.log(`추출된 줄 수: ${textLines.length}`);
}

if (process.argv.length < 3) {
    console.log('사용법: node srt_preprocess.js <srt파일경로>');
    process.exit(1);
}
preprocessSrt(process.argv[2]);
```

스크립트 생성 후 Bash로 실행한다:
```bash
node srt_preprocess.js "<SRT 파일 경로>"
```

### Step 4: 결과 확인

- 생성된 MD 파일의 첫 10줄을 Read로 읽어 사용자에게 보여준다
- 아래 형식으로 결과를 보고한다:

```
전처리 완료!

- 입력: {SRT 파일명}
- 출력: {MD 파일명}
- 추출된 줄 수: {N}줄
```

### Step 5: 정리

- 생성한 `srt_preprocess.js` 스크립트는 같은 폴더에 남겨둔다 (재사용 가능)
- 이전에 생성된 `srt_preprocess.py` 파일이 있다면 삭제한다 (Python 미설치 환경)
