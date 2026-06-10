---
name: magic-square-tdd
description: >-
  MagicSquare_xx ARRR TDD 실습 규약. validate_lines RED/GREEN/Golden/Refactor
  Command 실행 시 픽스처·Test ID·ECB·상수 SSOT·Phase 선언을 자동 적용.
---

# MagicSquare_xx TDD Skill

MagicSquare_xx **ARRR TDD** Command(`/red-test-plan` … `/refactor-safe`) 실행 시 이 Skill을 따릅니다.  
**SSOT:** `.cursorrules` · `docs/PRD.md` · `.cursor/commands/*.md`

---

## ARRR Command 파이프라인

| ARRR | 단계 | Command | 산출 |
|------|------|---------|------|
| **A** Ask | RED ③ | `/red-test-plan` | C2C·테스트 플랜 (파일 없음) |
| **A** Ask | RED ④ | `/red-skeleton` | `pytest.fail` 스켈레톤 |
| **R** Respond | GREEN | `/green-minimal` | 최소 `src/` + assert |
| **R** Respond | Approval | `/golden-master` | `tests/golden/*.approved.txt` |
| **R** Refine | ⑦ | `/refactor-smell` | 스멜 표 (수정 없음) |
| **R** Refine | ⑧ | `/refactor-safe` | Budget 내 리팩터 |

**대체 RED:** `/tdd-red` — assert 본문 RED (④ 스켈레톤 생략 가능)

**슬래시 단독:** 모든 Command는 **추가 입력·질문 없이** SSOT·채팅에서 Test ID 추출.

---

## Phase 선언 (첫 줄)

| Command | 선언 |
|---------|------|
| red-test-plan, red-skeleton | `Phase: red \| Layer: entity \| Track: Logic` |
| green-minimal, golden-master | `Phase: green \| Layer: entity \| Track: Logic` |
| refactor-smell, refactor-safe | `Phase: refactor \| Scope: src/ tests/ \| Track: Logic+UI` |
| tdd-red | `Phase: RED` |

Boundary Track: **`Layer: boundary`** 만 변경.

---

## Test ID (PRD SSOT)

| ID | FR | 시나리오 | Then 요약 |
|----|-----|----------|-----------|
| **T1** | FR-1 | incomplete | `status=incomplete`, `failed_lines=[]` |
| **T2** | FR-2 | fail | `status=fail`, `failed_lines`에 틀린 줄 |
| **T3** | FR-3 | pass | `status=pass`, `failed_lines=[]` |

Entity 보조 ID 예: `d-loc-01` — `grid_g1` 빈칸 좌표 (1-index row-major).

---

## 상수 SSOT — `entity/constants.py`

```python
GRID_SIZE = 4
CELL_MAX = 16
MAGIC_SUM = 34
```

- `src/`·`tests/` 픽스처: **리터럴 4/16/34 금지** → import
- `validate_lines.MAGIC_SUM` 등 중복 정의 시 **한 SSOT**로 수렴 (GREEN/refactor-safe)

---

## conftest — `grid_g1`

- 4×4, **0 × 2**, row-major
- blanks **(1,3), (2,2)** — Given 주석에 1-index 명시
- 경로: `tests/conftest.py`

---

## ECB import

| 계층 | 허용 | 금지 |
|------|------|------|
| entity | entity, constants | tests, boundary |
| command (`validate_lines`) | entity | tests |
| tests | public API, constants | 10선 합산·판정 로직 in test |

**E001~E005** raise/return/emit — **전 Phase 금지**

---

## AAA · Assert

- Act: `validate_lines(grid)` **1회**
- Assert: `result.status`, `result.failed_lines` only
- RED ④: Then = `pytest.fail("RED: {Test ID} — …")` **한 줄**
- GREEN: fail 제거 → 설계표 Then assert

---

## Golden Master

- 헬퍼: `tests/_approval.py` → `assert_matches_golden(actual, golden_id=...)`
- 파일: `tests/golden/{id}.approved.txt`
- 직렬화 (고정):

```text
int[6]: [status_code, fail_count, …]   # 1-index 좌표 규약
error: none
```

- `UPDATE_GOLDEN=1 pytest …` 로만 생성·갱신 — **수동 편집 금지**

---

## pytest 관례

```bash
pytest tests/test_validate_lines.py::test_<name> -v
python -m pytest tests/ -v
```

- RED: 대상 **FAILED** 기대
- GREEN/Golden/Refactor: **전부 PASS** Gate

---

## TDD 금지 (전 Command)

- assert 완화, `skip`, `xfail`, `@pytest.mark.skip`
- Logic Track **Domain Mock**
- RED에 `src/` 수정 (④ 이후 GREEN 제외)
- `git commit` / `push` — **사용자 요청 시만**

---

## 1 사이클 = 1 Test ID

RED 묶음 · GREEN · Golden · commit(요청 시) 모두 **Test ID 1개** 단위.

---

## 참조

- Docs Export: `magic-square-docs` Skill · `/export-session`
