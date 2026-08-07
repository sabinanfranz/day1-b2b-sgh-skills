# Validation Set — 이해형 (VAL-E) · 집행자: learning-audit

> **지위**: html-explain 산출물의 콘텐츠 합격 기준. **집행자 = learning-audit(별도 레인)** — 저자(html-explain)는 이 파일을 채점표로 쓰지 않는다(저자의 작성 규칙 정본은 `../../html-explain/references/expository-rules.md`). 판정은 각 항목의 **원천 self-check 전문**([H] 판독법 포함) 기준으로 수행 — 아래 "판정 기준 1줄"만으로 pass 금지.
> 판정값 = **pass / fail / 판정불가** 3값. 판정불가는 fail이 아님 — ⚠미검증 배지 유지로 라우팅(html-core §6 별도 레인 규약).
> severity 배정 원칙: output-schema P0 정의("혼자면 여기서 덮는다") + 산출물 존재 이유(30분 이해) 훼손 여부 대조.

| ID | 원천 | 판정 기준 (요지 1줄 — 전문은 원천) | 태그 | fail 시 |
|---|---|---|---|---|
| VAL-E-01 | C1 | 약어 첫 등장마다 "풀어쓰기 (약어)" | [G] | P1급 |
| VAL-E-02 | C2 | 도메인 용어 첫 등장 인라인 풀이 + Glossary 12+ + anchor | [G→H] | P1급 |
| VAL-E-03 | C3·C8 | 외부 사례마다 3구성(사건명+사실관계+시사) — 사건번호만 적기 0 | [H] | P1급 |
| VAL-E-04 | C4 | 추상 표현의 일상 어휘 매핑(표본 grep 0은 대리 — 충족 판정은 사람) | [H] | P1급 |
| VAL-E-05 | C5 | 패턴·trend 표현 첫 등장 1줄 풀이(self-contained) | [H] | P1급 |
| VAL-E-06 | C7 | FAQ ≥8, 그중 현실 행위 의문 5~7개 | [G→H] | P1급 |
| VAL-E-07 | C9 | 약어·section 참조가 클릭 가능한 anchor | [G] | P1급 |
| VAL-E-08 | C10 | 읽기 진입점 — 첫 방문자 안내·Hero·TL;DR·sticky TOC·progress | [G→H] | P1급 |
| VAL-E-09 | C14 | 외부 자료 언급이 실제 `<a target="_blank">` 링크(미확정은 placeholder+flag) | [G→H] | P1급 |
| VAL-E-10 | C16 | 장면은 결론을 벌어야 — 단정이 장면이 보여준 만큼만, 인과 한 절, 교훈 직렬화. **⚠과탐 가드**: 나선 설계의 짧은 도입은 결함 아님 | [H] | P1급 (관통 패턴이면 P0급 상향) |
| VAL-E-11 | 목적 대리 | **페르소나 워크스루 이해 등급(가능/부분/불가)에서 '불가(복붙만)' 개념 0** — "30분 이해" 목적 게이트의 대리 판정(직접 판정 불가하므로 워크스루가 근사) | [H] | **P0급** |

- C6(메타 표현)은 VF-01에서 이미 기계 판정 — 여기서 중복 심사하지 않는다(포인터).
- **접속 규칙**: fail 항목은 output-schema §6 판정표에 기재하고, P0급/P1급 fail은 §4 처방 방향에 **VAL ID를 키로** 등재 → learning-revise가 소비. 읽기형 처방 원천 = expository-rules C1~C16(마찰 처방이 아니라 이해 처방 중심).
- **동반 갱신**: 이 표의 행은 원천(expository-rules) 재구성 사본 — 원천 개정 시 동반 갱신(html-core §8 사본 명단).
