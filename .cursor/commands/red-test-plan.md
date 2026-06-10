# RED Test Plan — ARRR A단계 (Ask = RED ③)

**C2C 설계표·테스트 플랜만** 작성하는 커맨드입니다.  
코드·테스트 파일을 **생성·수정하지 않습니다**.

> **역할:** ARRR **A**(Ask) = RED ③ — *무엇을 검증할지* 설계만 확정하고, 구현은 `/red-skeleton` 이후 단계로 넘깁니다.

---

## 슬래시 단독 실행

`/red-test-plan` **만** 입력해도 실행합니다. **추가 입력·확인 질문 금지.**  
`.cursorrules` · `docs/PRD.md` · 채팅 · **magic-square-tdd** Skill에서 자동 추출. 모호하면 footnote 한 줄 가정.

## SSOT

| 문서 | 용도 |
|------|------|
| `.cursorrules` | Entity·Command·Boundary·TDD |
| `docs/PRD.md` | FR-1~4 · T1~T3 · 범위 |
| `.cursor/commands/tdd-red.md` | RED 시나리오·pytest 관례 |
| `.cursor/commands/export-session.md` | Export·보고 톤 |
| `magic-square-tdd` Skill | Test ID·픽스처·ECB |

## ARRR 위치

| 이전 | **현재** | 다음 |
|------|----------|------|
| — | **Ask RED ③** `/red-test-plan` | `/red-skeleton` |

---

## 자동 추출

| 추출 항목 | 소스 우선순위 |
|-----------|----------------|
| 세션 주제·범위 | 최근 채팅 → `docs/PRD.md` 범위·FR → `.cursorrules` 세션 범위 |
| 대상 Command·함수 | PRD FR · `.cursorrules` Command 절 |
| Test ID | PRD·채팅 시나리오 순서 (`T1`, `T2`, … 또는 `FR-n-Tk`) |
| Layer / Track | 기본 `Layer: entity`, `Track: Logic` (Boundary·UI는 아래 Track A 참고) |

---

## Phase 선언

응답 **첫 줄**에 반드시 선언합니다.

```
Phase: red | Layer: entity | Track: Logic
```

| 필드 | 값 | 설명 |
|------|-----|------|
| Phase | `red` | RED 설계 단계 (구현·테스트 파일 작성 전) |
| Layer | `entity` \| `boundary` | ECB 계층 — Rule1=Entity, Rule3=Boundary |
| Track | `Logic` \| `UI` | Logic=도메인·Command 검증 / UI=표시·입력 (세션 범위 밖이면 명시) |

**Track A (boundary):** 동일 커맨드를 재사용할 때 **`Layer: boundary`** 만 바꿉니다. 출력 4블록·금지 규칙은 동일합니다.

---

## 출력 — 4블록 (표 형식 필수)

아래 **4개 블록을 순서대로** 출력합니다. 각 블록은 **마크다운 표**로 작성합니다.

### 블록 1 — C2C (Rule1~3)

ECB → C2C 매핑:

| Rule | ECB | C2C 열 |
|------|-----|--------|
| Rule1 | Entity | PRD FR 인용 (도메인·불변식) |
| Rule2 | Command | To-Do **1개** (이번 RED 묶음에서 할 일 한 줄) |
| Rule3 | Boundary | Test ID + Given / When / Then |

**표 템플릿:**

| Rule | PRD FR 인용 | To-Do (1개) | Test ID | Given | When | Then |
|------|-------------|-------------|---------|-------|------|------|
| Rule1 (Entity) | (FR 원문 인용) | — | — | — | — | — |
| Rule2 (Command) | (관련 FR) | (이번 사이클 To-Do 1줄) | — | — | — | — |
| Rule3 (Boundary) | (테스트 루프 FR) | — | `T?` | (Arrange) | (Act 1회) | (Assert) |

- Rule3 행은 **이번 RED 묶음의 Test ID마다 1행** 추가 가능.
- Given/When/Then은 **테스트 코드가 아닌** 자연어·의사코드 수준.

---

### 블록 2 — Track B (RED 시나리오 표)

Logic Track 기준 상세 RED 표. UI Track이면 `대상 함수`를 UI 진입점·컴포넌트로 치환.

| Test ID | 대상 함수 | Given → Then | Invariant | Expected RED Failure |
|---------|-----------|--------------|-----------|----------------------|
| `T?` | `validate_lines` 등 | (입력 격자·상태 → 기대 status·failed_lines) | (깨지면 안 되는 불변식) | (pytest 실패 유형·메시지 요약) |

**Invariant 예 (MagicSquare_xx):** `MAGIC_SUM=34`, 10선 ID SSOT, incomplete 시 합 계산 생략, fail 시 `failed_lines`에 틀린 줄만.

**Expected RED Failure 예:** `AssertionError: status`, `TypeError` (스텁 `...`), import 누락 등 — **GREEN 미구현**으로 실패해야 함.

---

### 블록 3 — 테스트 플랜

| 항목 | 내용 |
|------|------|
| 테스트 파일 경로 | e.g. `tests/test_validate_lines.py` |
| 테스트 함수명 | e.g. `test_validate_lines_returns_incomplete_when_grid_has_zero` |
| conftest 픽스처 | e.g. `tests/conftest.py` — `valid_magic_square_grid`, `grid_with_zero` (필요 시만) |
| import | e.g. `validate_lines`, `MAGIC_SUM`, `ValidationResult`, `FailedLine`, `LINE_IDS` |
| pytest 명령 | `pytest tests/test_validate_lines.py::test_<이름> -v` 또는 묶음 `-k` |
| RED 묶음 범위 | 이번 플랜에 포함된 Test ID 목록 (e.g. `T1` incomplete only) |
| RED 확인 기준 | 실행 시 **FAILED** 기대; PASSED면 테스트·플랜 재검토 |

한 RED 사이클 = **한 테스트(또는 한 실패 원인)** 원칙을 플랜에 명시.

---

### 블록 4 — ECB·Mock 점검

| 점검 항목 | Logic Track | UI Track |
|-----------|-------------|----------|
| Domain Mock | **금지** — Entity·Command를 mock/stub/fake로 대체하지 않음 | UI 경계만 mock 가능 (세션 범위 내) |
| Command 호출 | `validate_lines(grid)` **실제 1회** Act | — |
| Boundary | 10선 합산·판정을 테스트에 **중복 구현 금지** | — |
| E001~E005 emit | **금지** — 에러 코드 emit·assert 경로 설계에 넣지 않음 | 동일 |
| assert 완화·skip | **금지** (`skip`, `xfail`, `@pytest.mark.skip` 등) | 동일 |
| `src/` | **읽기만** — 수정·스텁 추가 설계 금지 | 동일 |

점검 결과: 각 행 **OK / N/A / 위반(없어야 함)** 로 표 하단에 한 줄 요약.

---

## 금지 (이 커맨드 실행 시)

| 금지 | 이유 |
|------|------|
| `tests/` · `src/` **파일 생성·수정** | A단계는 설계만; 구현은 `/red-skeleton` 이후 |
| `src/` 수정·GREEN·REFACTOR | RED ③ 범위 밖 |
| `pytest.skip`, `xfail`, `@pytest.mark.skip` | TDD 우회 |
| assert 완화·조건 분기로 실패 회피 | RED 무효화 |
| Domain Mock (Logic Track) | Entity·Command 계약 검증 불가 |
| E001~E005 emit 설계 | 세션 범위·ECB 경계 밖 |

---

## RED 시나리오 우선순위 (참고 — `tdd-red.md` SSOT)

플랜 작성 시 **한 번에 하나**만 RED 묶음에 넣습니다.

1. **incomplete** — 격자에 `0` → `status == "incomplete"`, `failed_lines == []`
2. **fail** — `0` 없음, 합 ≠ `MAGIC_SUM` → `status == "fail"`, `failed_lines`에 `{id, sum, expected}`
3. **pass** — 정답 4×4 → `status == "pass"`, `failed_lines == []`

---

## 완료 한 줄

4블록 출력·금지 준수 확인 후, 응답 **마지막 줄**에 정확히 한 줄:

```
/red-skeleton 으로 넘길 준비됐다
```

---

## 참조

- 도메인·API·TDD: `.cursorrules`
- FR: `docs/PRD.md`
- RED assert: `.cursor/commands/tdd-red.md`
- ARRR: `.cursor/commands/red-test-plan.md` … `refactor-safe.md`
- Skill: **magic-square-tdd** · **magic-square-docs**
