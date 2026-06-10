---
name: magic-square-docs
description: >-
  MagicSquare_xx 세션 문서 Export. Report·Transcript·Checklist 작성 시
  템플릿·저장 경로·톤(tdd-red·export-session) 적용.
---

# MagicSquare_xx Docs Skill

`/export-session` 및 세션 **Report · Transcript · Checklist** 작성 시 이 Skill을 따릅니다.

**SSOT:** `.cursorrules` · `docs/PRD.md` · `.cursor/commands/export-session.md`

---

## 언제 사용

- 사용자가 세션 Export·보고서·Transcript·체크리스트 요청
- `/export-session` Command 실행
- ARRR 실습 **마일스톤** 문서화 (RED/GREEN/Golden/Refactor 완료 시)

---

## 저장 경로 (기본)

| 산출물 | 경로 | 템플릿 |
|--------|------|--------|
| Transcript | `Prompting/NN.Export-Transcript.md` | `templates/transcript-template.md` |
| Report | `Report/NN.REPORT.md` | `templates/report-template.md` |
| Checklist | `docs/session-NN-checklist.md` | `templates/checklist-template.md` |

`NN` = `Report/` 최대 번호 +1 (없으면 `05`).

---

## 톤·형식

- **한국어** 본문
- `tdd-red.md` · `export-session.md` 와 동일: Phase 선언, 표, fenced code, 금지 목록
- Turn Transcript: **User** / **Cursor** 교대
- Report: 요약 표 → ARRR 진행 → 산출물 → 다음
- 코드·pytest 출력은 그대로 인용 (왜곡 금지)

---

## 슬래시 단독 (`/export-session`)

추가 입력·질문 없이 채팅·워크스페이스에서 추출:

| 항목 | 소스 |
|------|------|
| 세션 주제 | PRD · `.cursorrules` |
| Test ID·Phase | 채팅 Command 출력 |
| 변경 파일 | git status 또는 대화 언급 |
| pytest 결과 | 대화 또는 마지막 실행 요약 |

---

## ARRR 진행 표 (Report 필수)

| ARRR | Command | Test ID | 결과 |
|------|---------|---------|------|
| Ask ③ | red-test-plan | T1 | 설계 완료 |
| Ask ④ | red-skeleton | T1 | FAILED |
| Respond | green-minimal | T1 | PASSED |
| Respond | golden-master | T1 | matched |
| Refine ⑦ | refactor-smell | — | S1 P0 |
| Refine ⑧ | refactor-safe | S1 | PASS 유지 |

---

## 금지

- `src/` · `tests/` **수정** (문서만)
- pytest로 코드 변경 유도
- `git commit` / `push` (사용자 요청 시만)
- Transcript **창작** — 채팅에 없는 Turn invent 금지

---

## 템플릿 사용법

1. 해당 `templates/*.md` 복사
2. `{placeholder}` 치환
3. 저장 경로에 Write

---

## 참조

- TDD 규약: `.cursor/skills/magic-square-tdd/SKILL.md`
- Export Command: `.cursor/commands/export-session.md`
