# Export Session — 세션 Transcript·Report Export

MagicSquare_xx ARRR 실습 **세션 종료 시** Transcript·Report·Checklist를 Export하는 커맨드입니다.

> **역할:** 채팅·pytest·변경 파일 맥락을 **문서 산출물**로 정리. 코드·테스트 **수정 금지**.

---

## 슬래시 단독 실행

`/export-session` **만** 입력해도 실행합니다. **추가 입력·확인 질문 금지.**  
현재 채팅·워크스페이스·`.cursorrules`·`docs/PRD.md`에서 세션 주제·Phase·Test ID를 자동 추출합니다.

---

## Phase 선언

```
Phase: export | Scope: docs/ | Track: Logic+UI
```

---

## SSOT

| 문서 | 용도 |
|------|------|
| `.cursorrules` | 도메인·TDD·ECB |
| `docs/PRD.md` | FR·범위 |
| `magic-square-docs` Skill | 템플릿·저장 경로 |

---

## 절차

| 단계 | 산출물 | 저장 경로 (기본) |
|------|--------|------------------|
| 1 | Transcript | `Prompting/NN.Export-Transcript.md` |
| 2 | Report | `Report/NN.REPORT.md` |
| 3 | Checklist | `docs/session-NN-checklist.md` |

`NN` = Report 폴더 기존 번호 +1 (없으면 `05`).

---

## Transcript 형식

템플릿: `.cursor/skills/magic-square-docs/templates/transcript-template.md`

- Turn 단위: **User** / **Cursor** 블록
- 코드·pytest 출력은 fenced block
- Phase 선언·Command 이름 보존

---

## Report 형식

템플릿: `.cursor/skills/magic-square-docs/templates/report-template.md`

| 섹션 | 내용 |
|------|------|
| 요약 | 세션 목적·판정 1줄 |
| ARRR 진행 | Ask/Respond/Refine 단계별 Command·Test ID |
| 산출물 | 변경 파일 표 |
| 다음 | 미완 Test ID·권장 Command |

---

## Checklist 형식

템플릿: `.cursor/skills/magic-square-docs/templates/checklist-template.md`

- RED/GREEN/Golden/Refactor 게이트 `[ ]` / `[x]`
- pytest 전부 PASS 여부
- commit 여부 (사용자 요청 시만)

---

## 금지

- `src/` · `tests/` 수정
- pytest 실행으로 **코드 변경** 유도
- `git commit` / `push` (사용자 요청 시만)

---

## 완료 한 줄

```
Export 완료: Prompting/ · Report/ · docs/checklist
```

---

## 참조

- Skill: `.cursor/skills/magic-square-docs/SKILL.md`
- TDD Skill: `.cursor/skills/magic-square-tdd/SKILL.md`
