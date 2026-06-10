# TDD RED — `validate_lines`

`validate_lines` Command에 대한 **RED 단계 전용** 커맨드입니다.  
한 사이클에 **테스트 1개**(또는 한 실패 원인 1개)만 추가합니다.

---

## Phase 선언

응답 **첫 줄**에 반드시 선언합니다.

```
Phase: RED
```

---

## 절차 (AAA)

| 단계 | 할 일 |
|------|--------|
| **Arrange** | 4×4 격자 fixture 준비. `0`(빈칸) 또는 `1~16`. `MAGIC_SUM` import 사용. |
| **Act** | `result = validate_lines(grid)` 한 번만 호출. |
| **Assert** | `result.status`, `result.failed_lines`만 검증. 10선 합산·판정 로직을 테스트에 직접 쓰지 않는다. |
| **Run** | `pytest tests/test_validate_lines.py -v` 실행 → **실패**가 정상. 통과하면 테스트가 잘못된 것. |

### RED 시나리오 우선순위 (한 번에 하나)

1. **incomplete** — 격자에 `0` 포함 → `status == "incomplete"`, `failed_lines == []`
2. **fail** — `0` 없음, 합 ≠ `MAGIC_SUM` → `status == "fail"`, `failed_lines`에 틀린 줄 `{id, sum, expected}`
3. **pass** — 정답 4×4 격자 → `status == "pass"`, `failed_lines == []`

---

## 수정 범위

| 허용 | 금지 |
|------|------|
| `tests/test_validate_lines.py` | `src/` 전체 (구현·스텁·타입·상수 추가·수정) |
| `tests/conftest.py` (fixture만) | `pyproject.toml`, `.cursorrules` |

---

## 금지

- `src/` **어떤 파일도** 수정·추가하지 않는다.
- assert **완화** (`==` → `in`, 범위 넓히기, `or` 조건 추가 등).
- `pytest.skip`, `xfail`, `@pytest.mark.skip`, `@pytest.mark.xfail`.
- 조건 분기·try/except로 실패를 우회한다.
- GREEN/REFACTOR용 구현을 미리 작성한다.
- 한 RED에 **여러 독립 시나리오**를 한 테스트에 몰아넣는다.

---

## pytest 예시

### incomplete (T3)

```python
def test_validate_lines_returns_incomplete_when_grid_has_zero():
    grid = [
        [16, 3, 2, 13],
        [5, 10, 11, 0],
        [9, 6, 0, 12],
        [4, 15, 14, 1],
    ]

    result = validate_lines(grid)

    assert result.status == "incomplete"
    assert result.failed_lines == []
```

### fail (합 ≠ MAGIC_SUM)

```python
def test_validate_lines_returns_fail_when_row_sum_not_magic_sum():
    grid = [
        [16, 3, 2, 13],
        [5, 10, 11, 8],  # row:1 합 ≠ MAGIC_SUM
        [9, 6, 7, 12],
        [4, 15, 14, 1],
    ]

    result = validate_lines(grid)

    assert result.status == "fail"
    assert len(result.failed_lines) >= 1
    failed = result.failed_lines[0]
    assert failed.id == "row:1"
    assert failed.sum != MAGIC_SUM
    assert failed.expected == MAGIC_SUM
```

### pass (정답 격자)

```python
def test_validate_lines_returns_pass_for_valid_magic_square():
    grid = [
        [16, 3, 2, 13],
        [5, 10, 11, 8],
        [9, 6, 7, 12],
        [4, 15, 14, 1],
    ]

    result = validate_lines(grid)

    assert result.status == "pass"
    assert result.failed_lines == []
```

### 실행

```bash
pytest tests/test_validate_lines.py -v
```

**기대 출력 (RED 성공):** 새 테스트가 `FAILED` — `AssertionError` 또는 스텁(`...`) 미구현으로 인한 실패.

```text
tests/test_validate_lines.py::test_validate_lines_returns_incomplete_when_grid_has_zero FAILED
```

통과(`PASSED`)하면 RED가 아니다. assert 또는 시나리오를 재검토한다.

---

## 보고 형식

RED 작업 완료 시 아래 형식으로 보고한다.

```markdown
Phase: RED

## 목표
- (이번 사이클에서 검증하려는 규칙 1문장)

## 변경
- 파일: `tests/test_validate_lines.py`
- 추가: `test_<이름>` (시나리오: incomplete | fail | pass)

## 실행
pytest tests/test_validate_lines.py::test_<이름> -v

## 결과
- 상태: FAILED (기대됨) | PASSED (RED 실패 — 테스트 재검토 필요)
- 실패 유형: AssertionError | TypeError | …
- 메시지: (pytest 마지막 1~2줄 요약)

## 다음
- GREEN: `validate_lines` 최소 구현으로 위 테스트 통과
```

---

## 참조

- 도메인·API·TDD 규칙: 프로젝트 루트 `.cursorrules`
- import: `from validate_lines import validate_lines, MAGIC_SUM, ValidationResult, FailedLine, LINE_IDS`
