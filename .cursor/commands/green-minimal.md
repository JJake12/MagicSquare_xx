# GREEN Minimal — ARRR R단계 (Respond = GREEN)

RED **1묶음**(Test ID 1개)을 **PASS**시키는 **`src/` 최소 구현** 전용 커맨드입니다.  
REFACTOR·다음 RED 묶음 선행 해결은 하지 않습니다.

> **역할:** ARRR **R**(Respond) = GREEN — 설계표 Then에 맞게 `pytest.fail` → assert 교체 후, **딱 그 Test ID만** 통과시키는 최소 코드.

---

## 슬래시 단독 실행

`/green-minimal` **만** 입력해도 실행합니다. **추가 입력·확인 질문 금지.**  
채팅·설계표·**FAILED** 테스트·**magic-square-tdd** Skill에서 Test ID·Then 추출.

## SSOT

| 문서 | 용도 |
|------|------|
| `.cursorrules` | Command·TDD |
| `docs/PRD.md` | FR·Then |
| `.cursor/commands/red-test-plan.md` | 설계표 |
| `magic-square-tdd` Skill | constants·ECB |

## ARRR 위치

| 이전 | **현재** | 다음 |
|------|----------|------|
| `/red-skeleton` | **Respond GREEN** `/green-minimal` | `/golden-master` |

---

## Skill 자동 참조

**magic-square-tdd Skill이 있으면 자동 따름.**  
(Skill과 본 커맨드 충돌 시 **Skill 우선**.)

---

## 선행 조건

| 항목 | 소스 |
|------|------|
| Test ID·Then | `/red-test-plan` 블록 1~2 · 블록 3 pytest 명령 |
| RED 스켈레톤 | `/red-skeleton` 또는 `/tdd-red`로 작성된 **FAILED** 테스트 |
| 대상 함수 | `.cursorrules` Command · 설계표 Track B |

---

## Phase 선언

응답 **첫 줄**에 반드시 선언합니다.

```
Phase: green | Layer: entity | Track: Logic
```

Track A(boundary) 재사용: **`Layer: boundary`** 만 바꿉니다.

---

## 절차

| 단계 | 할 일 |
|------|--------|
| **1. RED 재확인** | 대상 Test ID 테스트만 실행 → **FAILED** 확인 (`pytest.fail` 또는 assert 실패). 이미 PASSED면 GREEN 범위 아님 — 원인 보고. |
| **2. 최소 구현** | `src/`에 **이번 Test ID Then만** 만족하는 최소 코드 추가·수정. 다른 Test ID·시나리오 선행 구현 금지. |
| **3. assert 교체** | `tests/` — `pytest.fail("RED: …")` **제거**, 설계표 Then에 맞는 **assert 본문**으로 교체. AAA 주석 유지. |
| **4. PASS 확인** | 단일 Test ID → 해당 파일 전체 순으로 pytest 실행. **전부 PASSED** (회귀 없음). |
| **5. 보고** | PASS Test ID · 변경 파일 · 회귀 여부. commit은 사용자 요청 시만. |

**1커밋 = 1 RED 묶음:** 사용자가 commit을 요청할 때, 이번 Test ID 관련 `tests/`·`src/` 변경만 한 커밋에 담습니다.

---

## 구현 규칙

### 최소 구현 (Just Enough)

- **이번 RED 묶음의 Then**을 통과하는 **가장 짧은** 분기·로직만 작성.
- 예: `T1 incomplete`만 GREEN이면 — `0` 존재 검사 → `ValidationResult(status="incomplete", failed_lines=[])` 만. 10선 합산·fail·pass는 **다음 GREEN**까지 미구현.

### 상수 SSOT — 하드코딩·매직넘버 금지

| 금지 | SSOT |
|------|------|
| `34`, `4`, `16` 등 리터럴 in `src/` | `entity/constants.py` — `MAGIC_SUM`, `GRID_SIZE`, `CELL_MAX` 등 |
| 테스트 픽스처 숫자 | `entity/constants.py` import (기존 RED 규칙) |

`validate_lines.py` 등 Command 모듈은 상수를 **constants에서 import**하거나, 프로젝트 SSOT가 `validate_lines.MAGIC_SUM`이면 **한 곳만** 정의하고 중복 리터럴 금지.

### ECB 의존 방향

| 계층 | 허용 import | 금지 |
|------|-------------|------|
| **entity** | entity 내부, `entity/constants.py` | `tests/`, boundary, control/command 테스트 모듈 |
| **control/command** | entity | boundary, tests |
| **boundary (tests)** | public API·constants | — |

**entity는 boundary/control import 금지.**

### E001~E005

- `raise` / `return` / emit으로 **E001~E005** 에러 코드 경로 **금지**.
- GREEN은 정상 `ValidationResult` 반환만. 예외 기반 설계는 세션 범위 밖.

---

## assert 교체 (tests/)

`/tdd-red.md`와 동일 계약:

- Act: Command **1회** (e.g. `result = validate_lines(grid)`).
- Assert: `result.status`, `result.failed_lines` (및 설계표 Then 필드)만.
- **10선 합산·판정 로직을 테스트에 중복 구현 금지.**

```python
# Before (RED ④ skeleton)
pytest.fail("RED: T1 — status=incomplete, failed_lines=[]")

# After (GREEN)
assert result.status == "incomplete"
assert result.failed_lines == []
```

---

## 수정 범위

| 허용 | 금지 |
|------|------|
| `src/` — 이번 Test ID용 **최소** 구현 | 이번 RED 묶음 **외** Test ID 동시 해결 |
| `tests/` — 대상 함수의 `pytest.fail` → assert | REFACTOR (구조 개편·이름 정리·중복 제거 전용 작업) |
| `entity/constants.py` — SSOT 상수 (필요 시) | assert 완화 (`==` → `in`, `>= 1` 등) |
| | `pytest.skip`, `xfail`, `@pytest.mark.skip` |
| | GREEN 중 **다음 RED** 테스트 미리 추가 |

---

## pytest 명령 예시

**1) 단일 Test ID (이번 GREEN 대상)**

```bash
pytest tests/test_validate_lines.py::test_validate_lines_t1_incomplete_on_grid_g1 -v
```

**2) 파일 전체 (회귀 확인)**

```bash
pytest tests/test_validate_lines.py -v
```

**기대 (GREEN 성공):** 대상 Test ID **PASSED**, 기존 PASS 테스트 유지, 아직 RED인 테스트는 **FAILED** 가능.

```text
test_validate_lines_t1_incomplete_on_grid_g1 PASSED
test_…_t2_… FAILED          # 다음 RED — 정상
```

회귀(이전에 PASS였던 테스트 FAIL) → **즉시** 원인 수정 후 2) 재실행.

---

## git commit

- **`git commit` / `git push`는 사용자가 명시적으로 요청할 때만.**
- 요청 시: **1 RED 묶음 = 1 commit** — 메시지에 Test ID 포함 권장.

```text
green: T1 incomplete on grid_g1
```

---

## 완료 보고

```markdown
Phase: green | Layer: entity | Track: Logic

## GREEN 보고
| Test ID | 결과 | 비고 |
|---------|------|------|
| `T1` | PASSED | Then: status=incomplete, failed_lines=[] |

## 변경 파일
- `src/validate_lines.py` — incomplete 분기 최소 구현
- `tests/test_validate_lines.py` — pytest.fail → assert 교체

## 실행
pytest tests/test_validate_lines.py::test_validate_lines_t1_incomplete_on_grid_g1 -v
pytest tests/test_validate_lines.py -v

## 회귀
- 없음 | (있었음 → 수정 내역 1줄)

## 다음
- 다음 RED: `/red-test-plan` → `/red-skeleton` 또는 `/tdd-red`
- REFACTOR: 별도 Phase·커맨드 (본 커맨드 범위 밖)
```

---

## 금지 요약

| 금지 | 이유 |
|------|------|
| 이번 RED 묶음 외 Test ID 동시 해결 | 1 GREEN = 1 사이클 |
| REFACTOR | GREEN 범위 밖 |
| assert 완화·skip/xfail | TDD 우회 |
| 매직넘버·하드코딩 | constants SSOT |
| E001~E005 raise/return | 세션 범위 밖 |
| entity → boundary/control import | ECB 역방향 |
| 사용자 요청 없는 commit | `.cursorrules` |

---

## 참조

- RED 설계: `.cursor/commands/red-test-plan.md`
- RED 스켈레톤: `.cursor/commands/red-skeleton.md`
- RED assert: `.cursor/commands/tdd-red.md`
- 도메인·TDD: `.cursorrules`
- Skill: **magic-square-tdd** (있으면 자동 따름)
