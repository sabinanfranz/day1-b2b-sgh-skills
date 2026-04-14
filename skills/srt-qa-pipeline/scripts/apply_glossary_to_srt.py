"""
SRT 자막 교정 스크립트
=========================
글로서리 JSON의 Type 1/2/3 교정 사항을 SRT 자막에 정확히 적용한다.

전제
----
- 1차 전처리 MD의 line N은 SRT 자막 블록 #N의 본문과 1:1 대응된다.
- 글로서리의 line / line_range는 모두 MD 라인 번호(=SRT 블록 인덱스)를 가리킨다.
- SRT 본문이 <font ...>...</font>로 감싸여 있어도 텍스트 부분만 교체한다.

적용 규칙
----------
Type 1 (contextual_errors): 지정 라인 1곳에서만 error_word → correct_word
Type 2 (notation_errors)  : 전체 자막에서 error_word → correct_word (전역)
Type 3 (speech_pattern)   : line_range 안의 자막에서 error_phrase → correct_phrase
notes.other_observations.duplicate_line : 두 라인 본문이 정말 동일하면 뒷줄 삭제

사용법
------
python apply_glossary_to_srt.py <glossary.json> <input.srt> [output.srt]
output.srt 생략 시 {input}_corrected.srt 로 저장.
"""

from __future__ import annotations

import json
import os
import re
import sys
from dataclasses import dataclass, field
from typing import Iterable

# Windows 콘솔(cp949)에서도 한글/대시 출력 가능하도록 stdout/stderr를 UTF-8로 재설정
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    except (AttributeError, ValueError):
        pass


# ---------------------------------------------------------------------------
# SRT 파싱/직렬화
# ---------------------------------------------------------------------------

@dataclass
class Subtitle:
    index: str          # 원본 인덱스 문자열 (재정렬 시 무시 가능)
    timecode: str       # "HH:MM:SS,mmm --> HH:MM:SS,mmm"
    raw_lines: list[str]  # 본문 줄들 (HTML 태그 포함)


def parse_srt(content: str) -> list[Subtitle]:
    content = content.lstrip("\ufeff")
    blocks = re.split(r"\r?\n\r?\n", content.strip())
    subs: list[Subtitle] = []
    for block in blocks:
        lines = [ln for ln in re.split(r"\r?\n", block) if ln != ""]
        if len(lines) < 3:
            # 본문이 빈 자막이라도 보존하려면 별도 처리 필요. 보통 3줄 이상.
            continue
        idx, tc, *body = lines
        subs.append(Subtitle(index=idx.strip(), timecode=tc.strip(), raw_lines=body))
    return subs


def serialize_srt(subs: list[Subtitle]) -> str:
    out: list[str] = []
    for new_idx, sub in enumerate(subs, start=1):
        out.append(str(new_idx))
        out.append(sub.timecode)
        out.extend(sub.raw_lines)
        out.append("")  # 블록 구분 빈 줄
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------
# HTML 태그 보존하면서 본문만 교체
# ---------------------------------------------------------------------------

_TAG_RE = re.compile(r"<[^>]+>")


def replace_in_subtitle(sub: Subtitle, old: str, new: str) -> bool:
    """
    하나의 자막 블록(여러 줄 가능)에서 old → new 1회 치환.
    HTML 태그를 분리해 텍스트 세그먼트만 검사.
    한 자막 안에서는 첫 매치만 치환한다 (의도치 않은 다중 치환 방지).
    줄 경계에 걸린 매치(= 줄바꿈 포함된 old)는 한 줄 안에서만 검사하므로 잡지 못함.
    교체가 일어나면 True.
    """
    for li, line in enumerate(sub.raw_lines):
        # <tag> 와 텍스트로 분리
        parts = _TAG_RE.split(line)
        tags = _TAG_RE.findall(line)
        # 분리 결과: parts[0] tags[0] parts[1] tags[1] ... parts[-1]
        for pi, segment in enumerate(parts):
            if old in segment:
                parts[pi] = segment.replace(old, new, 1)
                # 재조립
                rebuilt: list[str] = []
                for k, p in enumerate(parts):
                    rebuilt.append(p)
                    if k < len(tags):
                        rebuilt.append(tags[k])
                sub.raw_lines[li] = "".join(rebuilt)
                return True
    return False


def joined_plain_text(sub: Subtitle) -> str:
    return _TAG_RE.sub("", " ".join(sub.raw_lines))


# ---------------------------------------------------------------------------
# 글로서리 적용
# ---------------------------------------------------------------------------

@dataclass
class ApplyReport:
    type1_applied: int = 0
    type1_missed: list[str] = field(default_factory=list)
    type2_applied: int = 0  # 치환된 자막 블록 수의 합
    type2_per_word: dict[str, int] = field(default_factory=dict)
    type3_applied: int = 0
    type3_missed: list[str] = field(default_factory=list)
    duplicates_removed: list[tuple[int, int]] = field(default_factory=list)  # (start_line, end_line)
    duplicates_skipped: list[tuple[int, int]] = field(default_factory=list)


def _entries(g: dict, key: str) -> Iterable[dict]:
    return g.get("glossary", {}).get(key, {}).get("entries", []) or []


def apply_glossary(glossary: dict, subs: list[Subtitle]) -> ApplyReport:
    report = ApplyReport()

    # ---- Type 2: 전역 표기 오류 ----
    for entry in _entries(glossary, "type2_notation_errors"):
        old, new = entry["error_word"], entry["correct_word"]
        hit = 0
        for sub in subs:
            if replace_in_subtitle(sub, old, new):
                hit += 1
        report.type2_per_word[f"{old} -> {new}"] = hit
        report.type2_applied += hit

    # ---- Type 1: 문맥 오류 (지정 라인) ----
    for entry in _entries(glossary, "type1_contextual_errors"):
        old, new = entry["error_word"], entry["correct_word"]
        line = int(entry["line"])
        idx = line - 1
        if not (0 <= idx < len(subs)):
            report.type1_missed.append(f"L{line} 범위 초과: {old}")
            continue
        if replace_in_subtitle(subs[idx], old, new):
            report.type1_applied += 1
        else:
            report.type1_missed.append(f"L{line} 미발견: {old}")

    # ---- Type 3: 발화 패턴 (라인 범위) ----
    for entry in _entries(glossary, "type3_speech_pattern_errors"):
        old = entry["error_phrase"]
        new = entry["correct_phrase"]
        if "line_range" in entry:
            start, end = int(entry["line_range"][0]), int(entry["line_range"][1])
        else:
            start = end = int(entry["line"])
        applied = False
        for line_no in range(start, end + 1):
            i = line_no - 1
            if not (0 <= i < len(subs)):
                continue
            if replace_in_subtitle(subs[i], old, new):
                applied = True
                report.type3_applied += 1
                break
        if not applied:
            label = f"L{start}-{end}" if start != end else f"L{start}"
            report.type3_missed.append(f"{label} 미발견: {old}")

    # ---- duplicate_line 처리 (notes.other_observations) ----
    notes = glossary.get("notes", {}).get("other_observations", []) or []
    indices_to_remove: set[int] = set()
    for note in notes:
        if note.get("type") != "duplicate_line":
            continue
        rng = note.get("line_range") or []
        if len(rng) != 2:
            continue
        a, b = int(rng[0]), int(rng[1])
        ia, ib = a - 1, b - 1
        if not (0 <= ia < len(subs) and 0 <= ib < len(subs) and ia != ib):
            report.duplicates_skipped.append((a, b))
            continue
        # 본문 비교는 글로서리 적용 후 시점 — 둘 다 같은 교정을 이미 받았다면 그대로 동일
        if joined_plain_text(subs[ia]).strip() == joined_plain_text(subs[ib]).strip():
            indices_to_remove.add(ib)
            report.duplicates_removed.append((a, b))
        else:
            report.duplicates_skipped.append((a, b))

    if indices_to_remove:
        kept = [sub for i, sub in enumerate(subs) if i not in indices_to_remove]
        subs.clear()
        subs.extend(kept)

    return report


# ---------------------------------------------------------------------------
# 진입점
# ---------------------------------------------------------------------------

def main() -> int:
    if len(sys.argv) < 3:
        print("사용법: python apply_glossary_to_srt.py <glossary.json> <input.srt> [output.srt]")
        return 1

    glossary_path = sys.argv[1]
    srt_path = sys.argv[2]
    if len(sys.argv) >= 4:
        output_path = sys.argv[3]
    else:
        base, ext = os.path.splitext(srt_path)
        output_path = f"{base}_corrected{ext or '.srt'}"

    with open(glossary_path, "r", encoding="utf-8") as f:
        glossary = json.load(f)

    with open(srt_path, "r", encoding="utf-8") as f:
        srt_content = f.read()

    subs = parse_srt(srt_content)
    print(f"[입력] {os.path.basename(srt_path)}: 자막 블록 {len(subs)}개 파싱")

    report = apply_glossary(glossary, subs)

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(serialize_srt(subs))

    # ---- 리포트 ----
    print("\n=== 적용 리포트 ===")
    print(f"[Type 2] 전역 표기 교체 — 총 {report.type2_applied}곳")
    for k, v in report.type2_per_word.items():
        print(f"  · {k}: {v}곳")
    print(f"[Type 1] 문맥 오류 교체 — {report.type1_applied}건 적용, {len(report.type1_missed)}건 미적용")
    for m in report.type1_missed:
        print(f"  · {m}")
    print(f"[Type 3] 발화 패턴 교체 — {report.type3_applied}건 적용, {len(report.type3_missed)}건 미적용")
    for m in report.type3_missed:
        print(f"  · {m}")
    print(f"[중복] 제거 {len(report.duplicates_removed)}건, 스킵 {len(report.duplicates_skipped)}건")
    for a, b in report.duplicates_removed:
        print(f"  · L{a}-L{b} 동일 → L{b} 삭제")
    for a, b in report.duplicates_skipped:
        print(f"  · L{a}-L{b} 동일하지 않음 → 스킵")

    print(f"\n[출력] {output_path}: 자막 블록 {len(subs)}개")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
