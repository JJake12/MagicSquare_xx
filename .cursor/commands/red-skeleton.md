# RED Skeleton — ARRR A단계 (RED ④)

`/red-test-plan` 설계표(블록 1~3)를 기준으로 **pytest.fail 스켈레톤만** `tests/`에 작성하는 커맨드입니다.  
**assert 본문·GREEN 구현은 하지 않습니다.**

> **역할:** ARRR **A**(Ask) = RED ④ — *테스트 파일 골격*만 확정. Then은 `pytest.fail` 한 줄로 RED를 고정합니다.

---

## 슬래시 단독 실행

`/red-skeleton` **만** 입력해도 실행합니다. **추가 입력·확인 질문 금지.**  
직전 `/red-test-plan` 블록 1~3 · `docs/PRD.md` · **magic-square-tdd** Skill에서 Test ID·함수명 추출.

## SSOT

| 문서 | 용도 |
|------|------|
| `.cursorrules` | ECB·TDD |
| `docs/PRD.md` | FR·Test ID |
| `.cursor/commands/red-test-plan.md` | C2C·플랜 |
| `magic-square-tdd` Skill | `grid_g1`·상수 import |

## ARRR 위치

| 이전 | **현재** | 다음 |
|------|----------|------|
| `/red-test-plan` | **Ask RED ④** `/red-skeleton` | `/green-minimal` |

---

## Skill 자동 참조

**magic-square-tdd Skill이 있으면 자동 따름.**  
(픽스처 명·격자 규약·import 경로·Test ID 명명 등 Skill과 본 커맨드가 충돌하면 **Skill 우선**.)

---

## 선행 조건

| 항목 | 소스 |
|------|------|
| C2C·Track B·테스트 플랜 | 직전 `/red-test-plan` 출력(채팅) 또는 동일 세션 설계표 |
| Test ID·함수명·pytest 명령 | 블록 3 테스트 플랜 |
| Given/When/Then | 블록 1 Rule3 · 블록 2 Track B |

---

## Phase 선언

응답 **첫 줄**에 반드시 선언합니다.

```
Phase: red | Layer: entity | Track: Logic
```

Track A(boundary) 재사용: **`Layer: boundary`** 만 바꿉니다.

---

## 절차

| 단계 | 할 일 |
|------|--------|
| 1. Read | `/red-test-plan` 블록 3 — 파일 경로·함수명·Test ID·RED 묶음 |
| 2. Fixture | `tests/conftest.py` — `grid_g1` (0 두 개, row-major) 필요 시 추가·갱신 |
| 3. Skeleton | 테스트 함수 1개 — AAA 주석 + Act(선택) + `pytest.fail` Then **한 줄** |
| 4. Run | 플랜의 pytest 명령 실행 → **FAILED** 기대 |
| 5. Report | Test ID · FAIL 한 줄 · 변경 파일(`tests/`만) |

한 RED 사이클 = **Test ID 1개** = **테스트 함수 1개**.

---

## AAA 스켈레톤 규칙

| 구역 | 내용 |
|------|------|
| **Given** | `# Given: …` 주석. `grid_g1` 등 conftest/fixture 또는 픽스처 데이터 |
| **When** | `# When: …` 주석. Command 1회 호출 **또는** When 생략(픽스처만 검증 시) |
| **Then** | **`pytest.fail("RED: {Test ID} — …")` 한 줄만** — assert 본문 금지 |

### Then 금지·허용

| 허용 | 금지 |
|------|------|
| `pytest.fail("RED: T1 — status=incomplete, failed_lines=[]")` | `assert …` 본문 |
| Act 결과를 변수에 담아도 **검증 assert 없음** | `pytest.skip`, `xfail`, `@pytest.mark.skip` |
| | 통과 더미 (`pass`, `return`, `assert True`) |
| | 조건 분기로 fail 회피 |

메시지 형식: `"RED: {Test ID} — {Then 요약}"` (설계표 Then과 1:1 대응).

---

## 상수 import (Entity SSOT)

격자 **픽스처 데이터**에 쓰는 `4`, `16`, `34` 등은 **리터럴 금지**. `entity/constants.py`에서 import.

```python
from entity.constants import GRID_SIZE, CELL_MAX, MAGIC_SUM
```

| 상수 | 용도 |
|------|------|
| `GRID_SIZE` | 4×4 |
| `CELL_MAX` | 1~16 상한 |
| `MAGIC_SUM` | 34 |

Command·타입 import는 설계표·플랜 따름 (e.g. `from validate_lines import validate_lines`).

> `entity/constants.py`가 없으면 **tests/만** 작업 중 import는 Skill·플랜 기준으로 두고, `src/` 생성은 **하지 않음** — 보고에 blocked 항목으로 명시.

---

## conftest — `grid_g1`

`tests/conftest.py`에 공통 픽스처 **`grid_g1`**:

- 4×4 `list[list[int]]`
- **0(빈칸) 정확히 2개**
- **row-major** (행 우선) 좌표로 Given 주석에 명시

**기본값 (SSOT 예):**

```python
import pytest

from entity.constants import MAGIC_SUM  # noqa: F401 — 픽스처·주석에서 참조


@pytest.fixture
def grid_g1() -> list[list[int]]:
    """4×4, blank(0) ×2, row-major. blanks: (1,3), (2,2)."""
    return [
        [16, 3, 2, 13],
        [5, 10, 11, 0],
        [9, 6, 0, 12],
        [4, 15, 14, 1],
    ]
```

다른 Test ID가 다른 격자를 요구하면 **별도 fixture** 추가; `grid_g1` 계약은 유지.

---

## 수정 범위

| 허용 | 금지 |
|------|------|
| `tests/test_*.py` (스켈레톤 추가) | `src/` 전체 (구현·스텁·`entity/constants.py` 생성 포함) |
| `tests/conftest.py` (`grid_g1` 등 fixture) | `pyproject.toml`, `.cursorrules` |
| | GREEN / REFACTOR |
| | assert 본문·통과 더미 |

---

## 템플릿 예시 — `test_d_loc_01_blank_coords_row_major`

Entity Track · 빈칸 좌표(row-major) Given 검증용 스켈레톤.

```python
import pytest

from entity.constants import GRID_SIZE


def test_d_loc_01_blank_coords_row_major(grid_g1):
    # Given: grid_g1 — 4×4, 0×2; blanks (1,3) and (2,2) row-major
    blanks = [
        (r, c)
        for r in range(GRID_SIZE)
        for c in range(GRID_SIZE)
        if grid_g1[r][c] == 0
    ]

    # When: (스켈레톤 — 좌표 열거만; Command 호출 없음)
    _ = blanks

    # Then: RED 고정 — assert 없음
    pytest.fail("RED: d-loc-01 — blank cells at (1,3) and (2,2) row-major")
```

Logic Track · `validate_lines` incomplete 스켈레톤 예:

```python
import pytest

from validate_lines import validate_lines


def test_validate_lines_t1_incomplete_on_grid_g1(grid_g1):
    # Given: grid_g1 — 4×4 with two zeros (row-major)
    grid = grid_g1

    # When: validate_lines once
    result = validate_lines(grid)

    # Then: RED skeleton only
    pytest.fail("RED: T1 — status=incomplete, failed_lines=[]")
```

---

## pytest 실행

플랜(블록 3)의 명령 그대로:

```bash
pytest tests/test_<module>.py::test_<name> -v
```

**기대:** `FAILED` + `pytest.fail` 메시지에 `RED: {Test ID}`.

```text
FAILED … — RED: d-loc-01 — blank cells at (1,3) and (2,2) row-major
```

`PASSED`면 RED ④ 실패 — Then·스킵·더미 여부 재검토.

---

## 완료 보고

작업 후 아래 형식으로 보고합니다.

```markdown
Phase: red | Layer: entity | Track: Logic

## RED Skeleton 보고
| Test ID | 결과 | FAIL 한 줄 |
|---------|------|------------|
| `d-loc-01` | FAILED (기대) | RED: d-loc-01 — blank cells at (1,3) and (2,2) row-major |

## 변경 파일 (tests/만)
- `tests/conftest.py` — `grid_g1` 추가
- `tests/test_<module>.py` — `test_<name>` 추가

## 실행
pytest tests/test_<module>.py::test_<name> -v

## 다음
- `/tdd-red`: `pytest.fail` → 설계표 Then에 맞는 assert 본문으로 교체
```

---

## 금지 요약

- `src/` 수정·추가
- assert 본문·통과 더미·skip/xfail
- 설계표에 없는 Test ID·함수 추가
- 한 함수에 여러 Test ID 혼합

---

## 참조

- 설계(RED ③): `.cursor/commands/red-test-plan.md`
- assert RED(이후): `.cursor/commands/tdd-red.md`
- 도메인·TDD: `.cursorrules`
- Skill: **magic-square-tdd** (있으면 자동 따름)
