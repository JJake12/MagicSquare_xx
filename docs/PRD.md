# MagicSquare_xx — Product Requirements Document (PRD)

| 항목 | 내용 |
|------|------|
| 프로젝트 | MagicSquare_xx |
| 버전 | 세션 3 (Rule · Command · Test Loop) |
| Author | 홍길동 |
| Reviewer | 홍길동 |
| 최종 갱신 | 2026-06-10 |
| SSOT 우선순위 | 본 PRD → `.cursorrules` → `src/validate_lines.py` |

---

## 1. 배경 · 문제

### 1.1 Mom Test — 진짜 문제

4×4 **부분 마방진** 학습자는 빈칸을 채운 뒤 **행·열·대각선(10선) 합 34**를 확인할 때, 일부 줄(예: 대각선)을 빼먹어 맞는지 판정하지 못하고 같은 시도를 반복하며 **20분** 같은 시간을 잃는다.

> Mom Test 증거: *「지난주 OO 과제에서 빈칸 2개 넣고 행·열·대각선 합 맞췄는데 **대각선 하나를 빼먹어서 20분** 날렸다.»*

### 1.2 세션 3 주제 (1문장)

**4×4 부분 마방진에서 빈칸을 채운 직후, 행·열·대각선 10선이 각각 34인지 빠르게 확정하고, 틀리면 어느 줄인지 바로 짚을 수 있게 검증 규칙과 테스트 루프를 만든다.** 미완성 격자(`0` 포함)는 `incomplete`로 구분한다.

*(앱·솔버·UI가 아니라 **판정·확인 비용**만 다룸)*

---

## 2. 페르소나 · R-G-I-O

| | 내용 |
|---|---|
| **Role** | 4×4 **부분** 마방진 학습자. 빈칸 2개(`0`)를 1~16으로 채운 뒤 **맞았는지 스스로 확인**해야 함 |
| **Goal** | 빈칸 채운 후 **10선 합 34 여부를 즉시 판정**하고, 틀리면 **어느 행·열·대각선**인지 식별 |
| **Input** | `grid: list[list[int]]` — 4×4 정수 격자. 셀 값 **0**(빈칸) 또는 **1~16** |
| **Output** | `validate_lines(grid)` → `ValidationResult` (아래 §5) |

### 예시 격자 (과제·픽스처 기준)

| | C0 | C1 | C2 | C3 |
|---|----|----|----|-----|
| R0 | 16 | 3 | 2 | 13 |
| R1 | 5 | 10 | 11 | **0** |
| R2 | 9 | 6 | **0** | 12 |
| R3 | 4 | 15 | 14 | 1 |

- 빈칸 2개, row-major 좌표 **(1,3), (2,2)** (1-index)
- conftest `grid_g1` SSOT와 동일

---

## 3. 범위

### 3.1 In Scope (세션 3)

| 계층 | 내용 |
|------|------|
| **Rule** | 10선 합 = 34 판정; `0` 포함 시 `incomplete` (합 검증 생략) |
| **Command** | `validate_lines(grid)` — 10선 검사 + fail 시 틀린 줄 반환 |
| **Test Loop** | RED → GREEN → REFACTOR; pytest; ARRR Command 파이프라인 |
| **Harness** | `pyproject.toml`, `src/validate_lines.py`, `tests/test_validate_lines.py` |

### 3.2 Out of Scope (명시적 제외)

| 제외 | 이유 (Mom Test) |
|------|-----------------|
| `Solver` / 빈칸 자동 채우기 | 고통은 **풀기**보다 **맞는지 확인** |
| `GridUI` / PyQt / 입력 핸들러 | UI는 표면 솔루션 |
| BCE 전체 · Entity(`MagicSquare`/`Cell`) · Boundary(`ResultDisplay`) | 세션 3는 **Command + Test Loop**만 |
| 1~16 **중복·범위** 검증 | 합 34 판정에 집중 |
| **E001~E005** 에러 코드 emit | ECB·세션 범위 밖 |

---

## 4. 도메인 규칙 (Entity)

### 4.1 격자 · 상수

| 항목 | 규칙 |
|------|------|
| 크기 | 4×4 `list[list[int]]` |
| 셀 값 | **0** (빈칸) 또는 **1~16** |
| 마법상수 | **34** (`MAGIC_SUM`) |
| 상수 SSOT | `entity/constants.py` — `GRID_SIZE=4`, `CELL_MAX=16`, `MAGIC_SUM=34` (리터럴 금지) |

### 4.2 도메인 규칙 R1~R5

| ID | 규칙 |
|----|------|
| **R1** | 행 R1~R4 각각 4셀 합 = 34 여부 판정 |
| **R2** | 열 C1~C4 각각 4셀 합 = 34 여부 판정 |
| **R3** | 주대각 D1(`diag:main`) 4셀 합 = 34 여부 판정 |
| **R4** | 부대각 D2(`diag:anti`) 4셀 합 = 34 여부 판정 |
| **R5** | 격자에 **0이 하나라도** 있으면 `status=incomplete`. **합 계산·34 비교 생략**. `failed_lines=[]` |

**우선순위:** R5(incomplete) → R1~R4 합 판정. `0` 없을 때만 pass/fail.

### 4.3 10선 ID (SSOT)

| 표기 | `LINE_IDS` | 셀 (0-index) |
|------|------------|--------------|
| R1~R4 | `row:0` ~ `row:3` | 해당 행 전체 |
| C1~C4 | `col:0` ~ `col:3` | 해당 열 전체 |
| D1 | `diag:main` | (0,0)(1,1)(2,2)(3,3) |
| D2 | `diag:anti` | (0,3)(1,2)(2,1)(3,0) |

`src/validate_lines.py`의 `LINE_IDS` 튜플이 단일 SSOT.

---

## 5. Command API

### 5.1 진입점

```python
def validate_lines(grid: list[list[int]]) -> ValidationResult: ...
```

- 구현 위치: **`src/validate_lines.py` 만**
- 테스트에서 10선 합산·판정 로직 **중복 금지**

### 5.2 타입

```python
Status = Literal["pass", "fail", "incomplete"]

@dataclass(frozen=True)
class FailedLine:
    id: str          # LINE_IDS 중 하나
    sum: int         # 해당 줄 실제 합
    expected: int    # 기본 MAGIC_SUM (34)

@dataclass(frozen=True)
class ValidationResult:
    status: Status
    failed_lines: list[FailedLine]
```

### 5.3 반환 계약

| `status` | 조건 | `failed_lines` |
|----------|------|----------------|
| `"incomplete"` | 격자에 `0` ≥ 1 (R5) | `[]` |
| `"fail"` | `0` 없음, 10선 중 ≥1줄 합 ≠ 34 | **틀린 줄만** `{id, sum, expected}` |
| `"pass"` | `0` 없음, 10선 모두 합 = 34 | `[]` |

**fail 시:** 틀린 줄 **누락 없음** — 10선 전부 검사 후 불일치 줄만 포함.

### 5.4 정답 격자 예 (pass)

```text
[16,  3,  2, 13]
[ 5, 10, 11,  8]
[ 9,  6,  7, 12]
[ 4, 15, 14,  1]
```

---

## 6. 기능 요구 (FR)

| ID | 요약 | 수용 기준 | Mom Test 연결 |
|----|------|-----------|---------------|
| **FR-1** | 불완전 격자 | `0` ≥ 1 → `status=incomplete`, `failed_lines=[]`. 합·34 비교 **미수행** | 미완성과 fail 구분 |
| **FR-2** | 합 불일치 | `0` 없음, 합≠34인 줄만 `failed_lines`, `status=fail` | 「34가 안 맞아 20분」 재현 |
| **FR-3** | 정답 격자 | `0` 없음, 10선 모두 34 → `status=pass`, `failed_lines=[]` | 한 번에 확정 |
| **FR-4** | 단일 Command | `validate_lines` **1회**로 10선 검증; 테스트에 판정 로직 중복 **금지** | 10선 빼먹기 방지 |

---

## 7. Boundary · 성공 기준

| # | 성공 기준 | 검증 |
|---|-----------|------|
| 1 | 한 번의 호출로 **10선×34** 검증 | FR-4, 통합 테스트 |
| 2 | RED: 합≠34 → `fail`; RED: `0` 포함 → `incomplete` | T2, T1 |
| 3 | GREEN: 정답 격자 → `pass` | T3 |
| 4 | fail 시 `failed_lines`에 **id·sum·expected** — 줄 누락 없음 | T2 assert |

### 7.1 Test ID · RED 우선순위

한 TDD 사이클 = **Test ID 1개**.

| Test ID | FR | 시나리오 | Then |
|---------|-----|----------|------|
| **T1** | FR-1 | incomplete — `grid_g1` 등 `0` 포함 | `status=incomplete`, `failed_lines=[]` |
| **T2** | FR-2 | fail — `0` 없음, 한 줄 합 ≠ 34 | `status=fail`, `failed_lines`에 `{id, sum, expected}` |
| **T3** | FR-3 | pass — 정답 4×4 | `status=pass`, `failed_lines=[]` |

**Entity 보조:** `d-loc-01` — `grid_g1` 빈칸 좌표 row-major (1-index).

### 7.2 픽스처 SSOT

| Fixture | 설명 |
|---------|------|
| `grid_g1` | 4×4, `0`×2, blanks (1,3)·(2,2) row-major — `tests/conftest.py` |

---

## 8. TDD · ARRR · Golden

### 8.1 TDD 규칙

| Phase | `src/` | `tests/` |
|-------|--------|----------|
| **RED** | 수정·스텁 **금지** | 테스트만 추가 |
| **GREEN** | **최소** 구현 | assert로 Then 검증 |
| **REFACTOR** | Budget 내 구조 개선 | 동작·Then 불변 |

**금지:** assert 완화, `pytest.skip` / `xfail`, Domain Mock(Logic Track), E001~E005.

### 8.2 ARRR Command 파이프라인

| ARRR | Command | 산출 |
|------|---------|------|
| Ask RED ③ | `/red-test-plan` | C2C·테스트 플랜 (코드 없음) |
| Ask RED ④ | `/red-skeleton` | `pytest.fail` 스켈레톤 |
| Respond | `/green-minimal` | 최소 `src/` + assert |
| Respond | `/golden-master` | `tests/golden/{id}.approved.txt` |
| Refine ⑦ | `/refactor-smell` | 스멜 표 (수정 없음) |
| Refine ⑧ | `/refactor-safe` | Change Budget 내 리팩터 |

**대체 RED:** `/tdd-red` — assert 본문 RED.

### 8.3 Golden Master (Approval Test)

| 항목 | 규칙 |
|------|------|
| 헬퍼 | `tests/_approval.py` → `assert_matches_golden` |
| 파일 | `tests/golden/{id}.approved.txt` |
| 생성 | `UPDATE_GOLDEN=1 pytest …` 만 — **수동 편집 금지** |
| 직렬화 | `int[6]: [...]` (1-index), `error: none` — 고정 줄 순서 |

---

## 9. ECB · 의존 방향

| 계층 | 책임 | import |
|------|------|--------|
| **Entity** | 규칙·상수 | `entity/constants.py` |
| **Command** | `validate_lines` | entity |
| **Boundary** | pytest·fixture·golden | public API·constants only |

- **entity → tests/boundary 금지**
- **tests에 10선 판정 로직 중복 금지**

---

## 10. 프로젝트 구조

```text
MagicSquare_xx/
├── .cursorrules
├── docs/
│   ├── PRD.md                 ← 본 문서
│   ├── mom-test-workbook.md
│   └── mom-test-simulation.md
├── src/
│   └── validate_lines.py      # Command (현재 스텁)
├── tests/
│   └── test_validate_lines.py # Boundary
├── pyproject.toml             # pytest pythonpath=src
└── .cursor/
    ├── commands/              # ARRR·tdd-red·export-session
    └── skills/                # magic-square-tdd · magic-square-docs
```

---

## 11. 비기능 · 협업

| 항목 | 규칙 |
|------|------|
| 언어 | 응답·주석·문서 **한국어** |
| Phase 선언 | TDD/ARRR 작업 시 응답 첫 줄 |
| Git | `commit` / `push` — **사용자 명시 요청 시만** |
| 1 사이클 | 1 Test ID · (요청 시) 1 commit |

---

## 12. 관련 문서

| 문서 | 설명 |
|------|------|
| [.cursorrules](../.cursorrules) | ECB·TDD·AI 협업 (실행 SSOT) |
| [mom-test-workbook.md](./mom-test-workbook.md) | Mom Test 워크북 |
| [mom-test-simulation.md](./mom-test-simulation.md) | 가상 인터뷰 시뮬레이션 |
| [Report/03.REPORT.md](../Report/03.REPORT.md) | Mom Test + R-G-I-O 워크북 |
| [Report/04.REPORT.md](../Report/04.REPORT.md) | Harness·커서룰·RED 커맨드 |
| [.cursor/skills/magic-square-tdd/SKILL.md](../.cursor/skills/magic-square-tdd/SKILL.md) | TDD·Test ID·픽스처 규약 |
| [.cursor/commands/](../.cursor/commands/) | ARRR·TDD Cursor Command |

---

*본 PRD는 MagicSquare_xx 세션 3 `validate_lines` Command 및 Test Loop의 요구사항 단일 기준 문서입니다.*
