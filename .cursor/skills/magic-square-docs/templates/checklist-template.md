# Session NN Checklist — MagicSquare_xx ARRR

| 항목 | 값 |
|------|-----|
| 세션 | {제목} |
| 날짜 | {YYYY-MM-DD} |
| SSOT | `.cursorrules` · `docs/PRD.md` |

---

## Gate

- [ ] `python -m pytest tests/ -v` — **전부 PASS** (Refactor 전 필수)
- [ ] `docs/PRD.md` FR 범위 준수
- [ ] E001~E005 경로 **없음**

---

## ARRR — Ask (RED)

- [ ] `/red-test-plan` — C2C 4블록 · `/red-skeleton` 준비 한 줄
- [ ] `/red-skeleton` — `pytest.fail` 스켈레톤 · 대상 Test ID **FAILED**
- [ ] (선택) `/tdd-red` — assert RED 경로

| Test ID | RED 확인 | 비고 |
|---------|----------|------|
| T1 incomplete | [ ] FAILED | FR-1 |
| T2 fail | [ ] FAILED | FR-2 |
| T3 pass | [ ] FAILED | FR-3 |

---

## ARRR — Respond (GREEN)

- [ ] `/green-minimal` — Test ID **PASSED** · 1 RED = 1 구현
- [ ] `/golden-master` — `UPDATE_GOLDEN=1` → matched **yes**
- [ ] golden **수동 편집 없음**

| Test ID | GREEN | Golden matched |
|---------|-------|----------------|
| {T?} | [ ] | [ ] |

---

## ARRR — Refine

- [ ] `/refactor-smell` — Gate PASS · 스멜 표 · safe 후보 1~3
- [ ] `/refactor-safe` — P0 **1개** · Budget OK · Gate PASS

| 스멜 ID | safe 완료 |
|---------|-----------|
| {S?} | [ ] |

---

## ECB · TDD 금지 점검

- [ ] assert 완화 · skip · xfail **없음**
- [ ] Logic Track Domain Mock **없음**
- [ ] tests에 10선 합산·판정 **중복 없음**
- [ ] 상수 SSOT (`entity/constants.py`) — 매직넘버 **없음**

---

## Git (사용자 요청 시만)

- [ ] 1 RED 묶음 = 1 commit
- [ ] push — 사용자 요청 시만

---

## Export

- [ ] `/export-session` — Transcript · Report · Checklist 저장

---

**판정:** [ ] 세션 목표 달성 · [ ] 추가 RED 필요 · [ ] 차단 (사유: ___)
