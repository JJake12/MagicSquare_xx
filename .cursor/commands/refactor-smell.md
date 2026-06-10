# Refactor Smell — ARRR R단계 (Refine ⑦)

**코드 스멜 탐지만** 수행하는 커맨드입니다.  
**수정·commit·테스트 변경은 하지 않습니다.**

> **역할:** ARRR **R**(Refine) = ⑦ — `src/`·`tests/`를 **읽기만** 하고 스멜 목록·우선순위·Change Budget 내 **후보**만 제시. 실행은 `/refactor-safe`.

---

## 슬래시 단독 실행

`/refactor-smell` **만** 입력해도 실행합니다. **추가 입력·확인 질문 금지.**  
Gate pytest 후 `src/`·`tests/` 정적 분석 — **코드 수정·commit 금지**.

## SSOT

| 문서 | 용도 |
|------|------|
| `.cursorrules` | ECB·TDD |
| `docs/PRD.md` | 계약 |
| `magic-square-tdd` Skill | 상수·ECB 힌트 |

## ARRR 위치

| 이전 | **현재** | 다음 |
|------|----------|------|
| `/golden-master` | **Refine ⑦** `/refactor-smell` | `/refactor-safe` |

---

## Skill 자동 참조

**magic-square-tdd Skill이 있으면 자동 따름.**  
(Skill과 본 커맨드 충돌 시 **Skill 우선**.)

---

## Phase 선언

응답 **첫 줄**에 반드시 선언합니다.

```
Phase: refactor | Scope: src/ tests/ | Track: Logic+UI
```

| 필드 | 값 |
|------|-----|
| Phase | `refactor` — Refine ⑦ (탐지만) |
| Scope | `src/` · `tests/` (읽기·분석) |
| Track | `Logic+UI` — Logic·UI 경계 모두 스캔 (세션 범위 밖 UI는 N/A 표기) |

---

## 전제 (중단 조건)

**반드시 먼저 실행:**

```bash
python -m pytest tests/ -v
```

| 결과 | 조치 |
|------|------|
| **전부 PASS** | 스멜 탐지 진행 |
| **하나라도 FAIL** | **즉시 중단** — 스멜 표 출력 금지. FAIL 1~3줄 보고 |

`/refactor-smell` 실행 시 에이전트가 위 Gate를 **먼저** 확인합니다. FAIL이면 **질문 없이** 중단.

---

## 절차 (읽기 전용)

| 단계 | 할 일 |
|------|--------|
| 1. Gate | `python -m pytest tests/ -v` — 전부 PASS 확인 |
| 2. Scan | `src/` · `tests/` 정적 분석 — 스멜 유형·위치·근거 |
| 3. Rank | P0 / P1 / P2 부여 (아래 기준) |
| 4. Budget | 각 후보가 Change Budget 이내인지 표기 |
| 5. Output | 스멜 표 + `/refactor-safe` 후보 **1~3개** |
| 6. Next | **P0 1개만** 골라 `/refactor-safe` 실행 안내 |

**코드 수정·파일 생성·commit 금지.**

---

## 스멜 유형 (열 고정)

표에 아래 유형 중 해당하는 것을 **복数 선택 가능** (주 스멜 1개 + 부 스멜).

| 유형 | 설명 | MagicSquare_xx 힌트 |
|------|------|---------------------|
| **Long Method** | 한 함수·메서드가 다중 책임·과도한 길이 | 10선 루프·분기 한 덩어리 |
| **Duplicated Code** | 동일·유사 로직 반복 | 행/열/대각 합산 copy-paste |
| **Mysterious Name** | 의도 불명 id·변수·약어 | `x`, `tmp`, `do_check` |
| **Magic Number** | SSOT 밖 리터럴 | `34`, `4`, `16` in `src/`·tests |
| **ECB 위반** | 역방향·층 혼합 import | entity → tests, tests에 10선 판정 로직 |
| **Feature Envy** | 다른 모듈 데이터를 과도히 조작 | helper가 `grid` 내부만 깊게 탐색 |

---

## 우선순위 (P0 / P1 / P2)

| 등급 | 기준 | 예 |
|------|------|-----|
| **P0** | 테스트·계약·ECB·SSOT 위반 — 리팩터 없으면 다음 GREEN 위험 | Magic Number in `src/`, ECB 역import, Boundary에 도메인 로직 |
| **P1** | 가독성·중복 — 동작은 맞으나 유지보수 부담 | Long Method, Duplicated 10선 |
| **P2** | 네이밍·미세 구조 — 선택적 개선 | Mysterious Name, 소규모 Feature Envy |

---

## Change Budget (`/refactor-safe` 1회 상한)

후보 제안 시 **한 번의 safe 리팩터**가 이 범위를 넘으면 표에 **Budget 초과** 표기하고 `/refactor-safe` 후보에서 제외하거나 분할 제안.

| 항목 | 상한 |
|------|------|
| 변경 파일 | **≤ 3** |
| 변경 클래스 | **≤ 1** |
| 변경·추출 메서드 | **≤ 3** |

---

## 출력 — 스멜 표 (필수)

마크다운 **표 1개 이상**. 행 = 발견된 스멜(또는 후보 그룹).

| ID | P | 스멜 유형 | 위치 (파일:줄·심볼) | 근거 1줄 | Budget |
|----|---|-----------|---------------------|----------|--------|
| S1 | P0 | Magic Number | `src/validate_lines.py:34` | `34` 리터럴, constants SSOT 아님 | OK |
| S2 | P1 | Duplicated Code | `src/validate_lines.py:…` | 행/열 합산 동일 패턴 3회 | OK |
| … | … | … | … | … | OK / 초과 |

- **ID:** `S1`, `S2`, … (후보 연결용)
- **Budget:** `OK` | `초과 (파일4…)` — 초과 시 safe 후보 제외

---

## 출력 — `/refactor-safe` 후보 (1~3개)

스멜 표 아래 **별도 표**. Change Budget **OK** 이고 P0·P1 우선.

| 후보 | 스멜 ID | 제안 리팩터 (1문장) | 예상 변경 |
|------|---------|---------------------|-----------|
| R1 | S1 | `MAGIC_SUM`을 `entity/constants.py` SSOT로 이동 | 파일 2, 메서드 0 |
| R2 | S2 | `_line_sum(cells)` 추출로 행/열 중복 제거 | 파일 1, 메서드 +1 |

**1~3개**만 — 욕심내어 한 번에 전부 해결 후보 금지.

---

## 완료 보고 + 다음 안내

```markdown
Phase: refactor | Scope: src/ tests/ | Track: Logic+UI

## Gate
python -m pytest tests/ -v → N passed (전부 PASS)

## 스멜 표
(위 표)

## /refactor-safe 후보
(위 표 1~3개)

## 다음
P0 후보 **1개**만 선택해 `/refactor-safe` 실행.
권장: R1 (S1 — Magic Number / ECB SSOT)
```

**다음 단계 문구 (응답 마지막에 포함):**

> P0 스멜 **1개**를 골라 `/refactor-safe` 를 실행하세요. 본 커맨드에서는 **코드를 수정하지 않았습니다.**

---

## 금지

| 금지 | 이유 |
|------|------|
| **코드·테스트·golden 수정** | Refine ⑦ = 탐지만 |
| **git commit / push** | safe 단계·사용자 요청까지 보류 |
| `/refactor-safe` 선행 실행 | smell → safe 순서 |
| pytest FAIL 상태에서 스멜 표 | Gate 미통과 |
| Budget 초과 후보를 safe 1회에 밀어넣기 | 회귀·리뷰 폭발 |

---

## 참조

- Safe 리팩터(다음): `.cursor/commands/refactor-safe.md`
- GREEN: `.cursor/commands/green-minimal.md`
- ECB·TDD: `.cursorrules`
- Skill: **magic-square-tdd** (있으면 자동 따름)
