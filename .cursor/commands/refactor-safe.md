# Refactor Safe — ARRR R단계 (Refine ⑧)

`/refactor-smell`에서 고른 **P0 후보 1개**를 Change Budget 내에서 **안전하게** 리팩터하는 커맨드입니다.

> **역할:** ARRR **R**(Refine) = ⑧ — 동작 불변·pytest 전부 PASS 유지. **한 smell · 한 safe 사이클.**

---

## 슬래시 단독 실행

`/refactor-safe` **만** 입력해도 실행합니다. **추가 입력·확인 질문 금지.**  
채팅의 `/refactor-smell` 스멜 표·후보 표에서 **P0 1순위 후보**를 자동 선택합니다.  
후보가 없으면 `/refactor-smell` 먼저 실행 안내 후 **중단**.

---

## Skill 자동 참조

**magic-square-tdd Skill이 있으면 자동 따름.** (충돌 시 Skill 우선.)

---

## Phase 선언

```
Phase: refactor | Scope: src/ tests/ | Track: Logic+UI
```

---

## SSOT

| 문서 | 용도 |
|------|------|
| `.cursorrules` | ECB·TDD |
| `docs/PRD.md` | FR·계약 불변 |
| `/refactor-smell` 출력 | 스멜 ID·Budget·후보 R1~R3 |
| `magic-square-tdd` Skill | 상수 SSOT·import 규약 |

---

## 전제 (Gate)

```bash
python -m pytest tests/ -v
```

| 결과 | 조치 |
|------|------|
| **전부 PASS** | 리팩터 진행 |
| **FAIL** | **중단** — GREEN/fix 먼저 |

리팩터 **직후·커밋 전** 동일 명령 **재실행** — 회귀 시 즉시 롤백·수정.

---

## Change Budget (1회 상한 — 초과 금지)

| 항목 | 상한 |
|------|------|
| 변경 파일 | **≤ 3** |
| 변경 클래스 | **≤ 1** |
| 변경·추출 메서드 | **≤ 3** |

Budget 초과 작업은 **분할** — 나머지는 다음 `/refactor-smell` → `/refactor-safe`.

---

## 절차

| 단계 | 할 일 |
|------|--------|
| 1. Select | P0 후보 **1개** (스멜 표 `R1` 권장) |
| 2. Plan | 변경 파일·심볼·Budget 표 1행 (실행 전 응답에 명시) |
| 3. Refactor | **동작 불변** 구조 개선만 — FR·Then·golden 변경 없음 |
| 4. Verify | `python -m pytest tests/ -v` — 전부 PASS |
| 5. Report | 대상 스멜 ID · 변경 파일 · 회귀 없음 |

---

## 허용 리팩터 (예)

| 스멜 | Safe 조치 |
|------|-----------|
| Magic Number | `entity/constants.py` SSOT로 이동·import 치환 |
| Duplicated Code | private helper 추출 (`_line_sum` 등) |
| Long Method | 조기 return·작은 함수 분리 (로직 동일) |
| Mysterious Name | rename (테스트·public API 시그니처 unchanged) |
| ECB 위반 | import 방향 수정 — public 계약 동일 |
| Feature Envy | 데이터와 연산을 같은 module로 이동 |

---

## 금지

| 금지 | 이유 |
|------|------|
| **기능 추가**·FR 확장 | GREEN/새 RED 범위 |
| **assert·golden·테스트 Then** 변경 | 계약 변경 |
| **E001~E005** 경로 추가 | 세션 범위 밖 |
| smell 표 **P0 외** 일괄 해결 | Budget·회귀 |
| Budget 초과 | 1 safe = 1 bounded change |
| `git commit` / `push` | 사용자 명시 요청 시만 |
| golden **수동** 수정 | Approval 무효 |

---

## ECB (리팩터 중)

- **entity** → boundary/control/tests import **금지**
- **tests** → 10선 판정 로직 **추가 금지** (이미 Boundary 금지)
- 상수 **리터럴 34/4/16** → `entity/constants.py`

---

## 완료 보고

```markdown
Phase: refactor | Scope: src/ tests/ | Track: Logic+UI

## Safe 리팩터 보고
| 스멜 ID | 후보 | 결과 |
|---------|------|------|
| S1 | R1 — Magic Number → constants SSOT | PASS 유지 |

## 변경 파일 (≤3)
- `src/entity/constants.py` — 신규|갱신
- `src/validate_lines.py` — import 치환

## Budget
파일 2 · 클래스 0 · 메서드 0 — OK

## Gate
python -m pytest tests/ -v → N passed

## 회귀
없음 | (있었음 → 수정 1줄)

## 다음
추가 스멜 → `/refactor-smell` 재실행
```

**응답 마지막 한 줄:**

```
/refactor-smell 로 잔여 스멜 재점검 가능
```

---

## 참조

- Smell(⑦): `.cursor/commands/refactor-smell.md`
- GREEN: `.cursor/commands/green-minimal.md`
- Skill: **magic-square-tdd**
