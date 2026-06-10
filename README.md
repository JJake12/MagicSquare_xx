# MagicSquare_xx

4×4 **부분 마방진** 학습 맥락에서, Mom Test로 문제를 검증하고 **`validate_lines` Command**로 10선(행·열·대각선) 합 34 판정을 TDD로 구현하는 프로젝트입니다.

**요구사항 SSOT:** [docs/PRD.md](docs/PRD.md)

| | |
|---|---|
| **Author** | 홍길동 |
| **Reviewer** | 홍길동 |
| **세션** | 3 — Rule · Command · Test Loop |

---

## 문제

부분 마방진을 맞춘 뒤 **10선 합 34**를 확인할 때, 대각선 등 일부 줄을 빼먹어 판정하지 못하고 같은 시도를 반복하며 시간을 낭비한다.

> Mom Test 증거: *「빈칸 2개 넣고 행·열·대각선 합 맞췄는데 **대각선 하나를 빼먹어서 20분** 날렸다.»*

세션 3는 **솔버·UI가 아니라** 「맞는지 한 번에 확정하고, 틀리면 어느 줄인지 짚기」에 집중한다. 미완성 격자(`0` 포함)는 `incomplete`로 구분한다.

---

## `validate_lines` — 핵심 API

```python
from validate_lines import validate_lines, ValidationResult

result = validate_lines(grid)  # 4×4, 셀 0 또는 1~16
# result.status: "pass" | "fail" | "incomplete"
# result.failed_lines: fail 시 틀린 줄만 [{id, sum, expected}]
```

| `status` | 조건 |
|----------|------|
| `incomplete` | 격자에 `0`이 하나라도 있음 — 합 검증 생략 |
| `fail` | `0` 없음, 10선 중 합 ≠ 34인 줄 존재 |
| `pass` | `0` 없음, 10선 모두 합 = 34 |

10선 ID: `row:0`~`row:3`, `col:0`~`col:3`, `diag:main`, `diag:anti` · 마법상수 **34** (`MAGIC_SUM`)

구현: [`src/validate_lines.py`](src/validate_lines.py) · 테스트: [`tests/test_validate_lines.py`](tests/test_validate_lines.py)

---

## 빠른 시작

```bash
pip install pytest
pytest tests/ -v
```

`pyproject.toml` — `pythonpath = ["src"]`, `testpaths = ["tests"]`

---

## TDD · ARRR

한 사이클 = **Test ID 1개** (RED → GREEN → Golden → Refactor).

| Test ID | 시나리오 | FR |
|---------|----------|-----|
| **T1** | incomplete (`0` 포함) | FR-1 |
| **T2** | fail (합 ≠ 34) | FR-2 |
| **T3** | pass (정답 격자) | FR-3 |

| ARRR | Cursor Command |
|------|----------------|
| Ask — RED 설계 | `/red-test-plan` → `/red-skeleton` |
| Respond — GREEN | `/green-minimal` → `/golden-master` |
| Refine | `/refactor-smell` → `/refactor-safe` |

대체 RED: `/tdd-red` · 세션 Export: `/export-session`

규칙 상세: [`.cursorrules`](.cursorrules) · [`.cursor/skills/magic-square-tdd/SKILL.md`](.cursor/skills/magic-square-tdd/SKILL.md)

---

## 범위

**포함:** 10선 합 34 판정, `validate_lines`, pytest Test Loop, ARRR Cursor Command

**제외:** Solver, UI, BCE 전체, 1~16 중복·범위 검증, E001~E005

---

## 프로젝트 구조

```text
MagicSquare_xx/
├── docs/PRD.md              # 요구사항 SSOT
├── src/validate_lines.py    # Command
├── tests/                   # Boundary (pytest)
├── .cursorrules             # ECB · TDD
└── .cursor/
    ├── commands/            # ARRR · tdd-red
    └── skills/              # magic-square-tdd · magic-square-docs
```

---

## 문서

| 문서 | 설명 |
|------|------|
| [**docs/PRD.md**](docs/PRD.md) | 기능 요구(FR)·API·Test ID·ARRR·Golden |
| [docs/mom-test-workbook.md](docs/mom-test-workbook.md) | Mom Test 워크북 |
| [docs/mom-test-simulation.md](docs/mom-test-simulation.md) | 가상 인터뷰 시뮬레이션 |
| [Report/03.REPORT.md](Report/03.REPORT.md) | Mom Test + R-G-I-O 워크북 |
| [Report/04.REPORT.md](Report/04.REPORT.md) | Harness · 커서룰 · RED 커맨드 |

---

## Mom Test (STEP 1)

1. **과거 사실**만 묻기 — 「마지막으로 ~했을 때」, 「몇 분 걸렸어?」
2. **가설·솔루션 금지** — 「만들면 좋겠어?」, 「이 기능 필요해?」
3. **표면 문제 ≠ 진짜 문제** — 솔루션이 섞인 문장은 표면 문제로 따로 보관

---

*상세 요구·수용 기준·픽스처 규약은 [docs/PRD.md](docs/PRD.md)를 따릅니다.*
