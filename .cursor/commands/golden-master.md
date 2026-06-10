# Golden Master — Approval Test 구축·검증

**GREEN PASS 직후**, 대상 Test ID의 **Golden Master(Approval Test)** 를 구축·검증하는 커맨드입니다.  
구현을 바꾸지 않고 **승인된 출력 스냅샷**으로 회귀를 잡습니다.

> **역할:** GREEN으로 PASS된 Test ID에 대해 `tests/golden/{id}.approved.txt` 기준선을 만들고, `assert_matches_golden`으로 **matched** 를 확인합니다.

---

## 슬래시 단독 실행

`/golden-master` **만** 입력해도 실행합니다. **추가 입력·확인 질문 금지.**  
채팅·PASS 테스트·**magic-square-tdd** Skill에서 Test ID·golden_id 추출.

## SSOT

| 문서 | 용도 |
|------|------|
| `.cursorrules` | 계약 |
| `docs/PRD.md` | FR |
| `.cursor/commands/green-minimal.md` | GREEN 전제 |
| `magic-square-tdd` Skill | golden 직렬화·`int[6]` |

## ARRR 위치

| 이전 | **현재** | 다음 |
|------|----------|------|
| `/green-minimal` | **Respond Approval** `/golden-master` | `/refactor-smell` |

---

## Skill 자동 참조

**magic-square-tdd Skill이 있으면 자동 따름.**  
(Skill과 본 커맨드 충돌 시 **Skill 우선**.)

---

## Phase 선언

응답 **첫 줄**에 반드시 선언합니다.

```
Phase: green | Layer: entity | Track: Logic
```

Track A(boundary) 재사용: **`Layer: boundary`** 만 바꿉니다.

---

## 전제

| 항목 | 조건 |
|------|------|
| 대상 Test ID | `/green-minimal` 또는 동등 GREEN으로 **pytest PASS** 확인됨 |
| assert 본문 | `pytest.fail` 제거 완료 — Then assert가 이미 통과 |
| 구현 | 이번 Test ID용 **최소 GREEN** 상태 (REFACTOR 전) |

전제 미충족 시 Golden Master 작업 **중단** — 먼저 `/green-minimal` 완료.

---

## Golden ID ↔ 파일 경로

| Test ID (예) | golden 파일 |
|--------------|-------------|
| `T1` | `tests/golden/t1.approved.txt` |
| `d-loc-01` | `tests/golden/d-loc-01.approved.txt` |

- `{id}` = 설계표 Test ID를 **소문자·파일 안전** 그대로 사용 (공백 → `-`, 슬래시 금지).
- 한 Test ID = **한** `.approved.txt`.

---

## 절차

| 단계 | 할 일 |
|------|--------|
| **0. PASS 재확인** | 대상 Test ID 단일 pytest → **PASSED** |
| **1. 헬퍼** | `tests/_approval.py` — `assert_matches_golden` 없으면 **생성** |
| **2. 연결** | 대상 테스트에서 Act 결과를 **직렬화** → `assert_matches_golden(actual, golden_id="{id}")` 호출 |
| **3. 기준 생성** | `UPDATE_GOLDEN=1` 로 pytest 실행 → `tests/golden/{id}.approved.txt` **자동 생성·갱신** |
| **4. matched 확인** | `UPDATE_GOLDEN` **없이** 동일 pytest → **matched** (PASSED). diff 없음 |

순서 **3 → 4** 는 반드시 분리. 3에서 만든 golden을 4에서 검증.

---

## `tests/_approval.py` — `assert_matches_golden`

없으면 아래 계약으로 생성합니다.

```python
import os
from pathlib import Path

GOLDEN_DIR = Path(__file__).resolve().parent / "golden"


def assert_matches_golden(actual: str, *, golden_id: str) -> None:
    """Compare actual serialized output to tests/golden/{golden_id}.approved.txt."""
    path = GOLDEN_DIR / f"{golden_id}.approved.txt"
    if os.environ.get("UPDATE_GOLDEN") == "1":
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(actual, encoding="utf-8", newline="\n")
        return
    if not path.is_file():
        raise AssertionError(f"golden missing: {path}")
    expected = path.read_text(encoding="utf-8")
    if actual != expected:
        raise AssertionError(
            f"golden mismatch: {path}\n--- expected ---\n{expected}--- actual ---\n{actual}"
        )
```

- **UPDATE_GOLDEN=1:** golden 파일 **쓰기만** (assert 통과). CI·일반 실행에서는 설정 금지.
- **UPDATE_GOLDEN 없음:** 바이트 단위 **완전 일치** (`actual == expected`).

---

## 직렬화 규격 (SSOT)

Golden 내용은 **수동 편집·임의 축약 금지** (아래 규격으로만 `UPDATE_GOLDEN=1` 생성).

### 1) `int[6]` — **1-index**

6개 정수 배열. **모든 인덱스·좌표 값은 1-based.**

| 위치 | 의미 (예: ValidationResult 요약) |
|------|----------------------------------|
| `[0]` | status 코드: `0=pass`, `1=fail`, `2=incomplete` |
| `[1]` | `failed_lines` 개수 |
| `[2]~[5]` | 첫 failed line 보조 필드 또는 `0` 패딩 |

**한 줄 포맷 (고정):**

```text
int[6]: [0, 0, 0, 0, 0, 0]
```

- 대괄호·쉼표·공백 포함 **문자열 그대로** golden에 기록.
- 좌표가 포함될 때: `(row,col)` 도 **1-index** — e.g. blank `(2,4)` not `(1,3)`.

### 2) 에러 코드 문자열 (고정)

에러 코드가 없으면 **빈 줄 금지** — 명시적 `none` 한 줄.

```text
error: none
```

에러 코드가 있을 때 (세션 확장 시):

```text
error: E00N
```

- `E001`~`E005` — **대문자 E + 3자리 숫자**, 접두 외 변형 금지.
- 본 세션 GREEN 범위에서는 **`error: none`** 만 기대 (E001~E005 emit 금지와 일치).

### 3) 전체 golden 파일 예 (`T1`)

```text
int[6]: [2, 0, 0, 0, 0, 0]
error: none
```

- 줄 순서: **`int[6]` → `error:`** 고정.
- trailing newline 1개 (UTF-8, `\n`).

테스트에서 직렬화 헬퍼를 두면 Skill·프로젝트 SSOT를 따릅니다.

---

## 테스트 연결 예

```python
from tests._approval import assert_matches_golden


def test_validate_lines_t1_incomplete_on_grid_g1(grid_g1):
    result = validate_lines(grid_g1)
    assert result.status == "incomplete"
    assert result.failed_lines == []

    actual = "int[6]: [2, 0, 0, 0, 0, 0]\nerror: none\n"
    assert_matches_golden(actual, golden_id="t1")
```

직렬화는 **함수 한 곳**에서 생성 — 테스트마다 문자열 하드코딩 duplication 최소화.

---

## pytest 명령

**3) 기준 파일 생성·갱신**

```bash
UPDATE_GOLDEN=1 pytest tests/test_validate_lines.py::test_validate_lines_t1_incomplete_on_grid_g1 -v
```

Windows (PowerShell):

```powershell
$env:UPDATE_GOLDEN=1; pytest tests/test_validate_lines.py::test_validate_lines_t1_incomplete_on_grid_g1 -v
```

**4) matched 확인 (UPDATE_GOLDEN 없음)**

```bash
pytest tests/test_validate_lines.py::test_validate_lines_t1_incomplete_on_grid_g1 -v
```

회귀 확인 (같은 파일 전체):

```bash
pytest tests/test_validate_lines.py -v
```

---

## 금지

| 금지 | 이유 |
|------|------|
| **golden 파일 수동 편집**으로 matched 통과 | Approval Test 무력화 — 반드시 `UPDATE_GOLDEN=1` + 동일 직렬화 |
| `UPDATE_GOLDEN=1` 없이 golden 추가만 | 기준선 출처 불명 |
| 직렬화 규격 임의 변경 (`int[5]`, 0-index 좌표 등) | diff·SSOT 깨짐 |
| assert 완화로 golden 단계 우회 | TDD·Approval 이중 우회 |
| `src/` 기능 추가 (Golden용이 아닌) | 본 커맨드는 tests/golden·`_approval` 중심 |

---

## 수정 범위

| 허용 | 금지 |
|------|------|
| `tests/_approval.py` | `src/` (Golden 전용 로직 추가) |
| `tests/golden/{id}.approved.txt` (`UPDATE_GOLDEN=1`로만 생성·갱신) | golden 수동 수정 |
| 대상 테스트 — `assert_matches_golden` 연결·직렬화 호출 | REFACTOR·다른 Test ID golden 일괄 |

`git commit` / `git push`: **사용자 명시 요청 시만**. golden + `_approval` + 테스트 연결을 **한 Test ID 단위**로 커밋 권장.

---

## 완료 보고

```markdown
Phase: green | Layer: entity | Track: Logic

## Golden Master 보고
| Test ID | golden 경로 | matched | diff 요약 |
|---------|-------------|---------|-----------|
| `T1` | `tests/golden/t1.approved.txt` | yes | (none) |

## 실행
UPDATE_GOLDEN=1 pytest tests/test_validate_lines.py::test_validate_lines_t1_incomplete_on_grid_g1 -v
pytest tests/test_validate_lines.py::test_validate_lines_t1_incomplete_on_grid_g1 -v

## 변경 파일
- `tests/_approval.py` — assert_matches_golden (신규|기존)
- `tests/golden/t1.approved.txt` — UPDATE_GOLDEN=1 생성
- `tests/test_validate_lines.py` — golden 연결

## mismatch 시
- diff: expected vs actual 마지막 블록 3~5줄 인용
- 조치: 구현·직렬화 수정 후 3→4 재실행 (golden 수동 편집 금지)
```

**matched = no** 이면 GREEN·Golden **미완료** — diff 요약 필수.

---

## 참조

- GREEN: `.cursor/commands/green-minimal.md`
- RED 설계: `.cursor/commands/red-test-plan.md`
- 도메인·TDD: `.cursorrules`
- Skill: **magic-square-tdd** (있으면 자동 따름)
