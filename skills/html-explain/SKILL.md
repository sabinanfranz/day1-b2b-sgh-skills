---
name: html-explain
description: 읽어서 '이해'시키는 문서를 시각 학습자료(standalone HTML)로 만든다. 독자=수용자, 성공=내용 이해(Bloom: Understand), 단방향 — 학습자가 산출물 밖에서 직접 만들거나 도구를 실행하지 않는다. 리서치·리포트·정책·판례·시장분석·백서·개념 설명처럼 '읽고 이해하면 끝'인 .md에 쓴다(예: OpenAI 아시아 GTM 전략 리서치, 법률 의견서). Use when 사용자가 설명·리서치·리포트 성격의 .md를 읽고 이해하는 학습/온보딩 자료로 시각화 요청할 때. Trigger keywords ".md 시각화", "md to html", "md html 변환", "리서치 html", "리포트 시각화", "설명 자료 html", "온보딩 html(읽기형)", "처음 보는 사람도 이해 html", "비주얼라이즈", "standalone html 학습자료". Do NOT use when 학습자가 산출물 밖에서 절차를 직접 따라 하거나 도구를 실행해야 하는 실습·설치·CLI·빌더형 교안(전이가 목표)이면 → html-coach 사용. 단순 마크다운 preview·기존 HTML 수정·debug·외부 의존성(React·Vue·CDN) OK한 정식 페이지도 비대상.
---

> **번들 배치**: 이 플러그인의 다섯 스킬(html-coach·html-explain·html-core·learning-audit·learning-revise)은 형제 폴더로 함께 설치된다. 본문·참조 문서의 `html-core/...`·`learning-audit/...` 같은 스킬 경로 표기는 **이 스킬 폴더 기준 형제 디렉토리**(예: `../html-core/SKILL.md`)를 가리킨다.

# .md → 지식 이해형 standalone HTML (html-explain)

## Purpose
설명·리서치 성격의 .md를, 도메인 지식 0인 **독자가 30분 내 내용을 이해**하도록 standalone HTML(외부 의존성 0)로 시각화한다. 산출물 자체가 **읽고 끝나는 학습 콘텐츠**다(독자=수용자, 단방향). 매번 reproduce되는 결함(약어·외부 사례 단순 인용·추상 표현·메타 노출 등)을 자동 회피하고, "직관적으로/처음 보는 사람도 이해" 같은 추상 지시를 검증 가능한 기준으로 전환한다.

## 경계 — 이 스킬인가, html-coach인가 (한 질문)
> **"학습자가 이 산출물 '밖에서' 무언가를 직접 생성·실행·조작하는가?"**
> **아니오(읽고 이해하면 끝) = html-explain (이 스킬).** 예(밖에서 직접 수행·전이) = html-coach.

라우팅 노트: 절차어("설치·GTM·플로우·단계")가 섞여도 **읽기만 하면 이 스킬**이다(예: "우리 시스템은 이런 단계로 동작합니다"를 읽는 프로세스 설명서). 모호하면 **기본값 = html-explain**(더 흔하고 가벼움). html-coach는 "직접 수행·전이" 신호가 명시될 때만.

## When NOT to Use
- 학습자가 따라 만들고 새 문제에 전이해야 하는 절차·설치·CLI·빌더형 교안 → **html-coach**
- 단순 마크다운 preview·기존 HTML 수정·debug·외부 의존성 OK한 정식 페이지

## Inputs · Audience
`html-core` SKILL.md의 §0(입력 2개·청중·흐름)을 따른다.

## Workflow
1. **공유 생산엔진 적용** — 같은 플러그인의 `../html-core/SKILL.md`를 Read해 §1 TDS 비주얼(+**구조 번역 V1~V6 필수 스캔·페이지네이션 필수 판정** — §1 구조 번역 레이어 블록) · §2 이중 humanize · §3 기본 인터랙션 9개+P · §4 기술요구 · §5 생성공정 · §6 검증 · §7 보고를 그대로 따른다.
2. **이해형 콘텐츠 규칙 적용** — `references/expository-rules.md`(C1~C10·C14·C16 + C4 매핑표 + C3 예시)를 작성 중 항상 적용.
   - 핵심: 약어 풀어쓰기 · 도메인 용어 인라인 풀이 + Glossary · 외부 사례 3구성 · 추상→일상어 · self-contained 문맥 · 현실 의문 FAQ · 읽기 진입점(Hero/TL;DR/TOC) · 외부 자료 실제 링크.
3. **검증(verification)** — `html-core/references/verification-set.md`(**VF-01~15 무조건 통과 게이트** — VF-16은 validation 단계에서 audit가 심사) + expository-rules §self-check. 위반 즉시 수정. 수정 후 재실행 범위·루프 캡은 verification-set.md의 실패 경로(단일 정본)를 따름.
4. **validation 사이클(필수)** — VF PASS 후 **learning-audit(읽기형 모드 — 별도 레인; 티어: 기본 quick, 다페이지·대형 문서는 full)**를 호출해 `learning-audit/references/validation-set-explain.md`(VAL-E) 심사 + 독자 페르소나 워크스루. fail·발견 → **learning-revise**(읽기형 처방: expository-rules 기반) → re-audit. 종료 계약 = 전부 해소 AND 신규 P0=0 AND VAL P0급 fail 0(최대 3사이클, 초과 시 사용자 에스컬레이션).
5. **보고** — html-core §7 형식(VF 결과표·스캔/페이지네이션 판정 기록·validation 사이클 요약 포함) + 이해 규칙 검증 결과.

## Related
- 공유 엔진: `html-core` (INTERNAL)
- 절차·교안형은: `html-coach`
