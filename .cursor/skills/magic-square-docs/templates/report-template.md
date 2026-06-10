# Report NN — {세션 제목}

| 항목 | 내용 |
|------|------|
| 프로젝트 | MagicSquare_xx |
| 단계 | {세션 단계 — e.g. 세션 3 ARRR TDD} |
| 보고서 생성일 | {YYYY-MM-DD} |
| 목적 | {1문장} |

**관련 Transcript:** [Prompting/NN.Export-Transcript.md](../Prompting/NN.Export-Transcript.md)

---

## 1. 요약

| 구분 | 결과 |
|------|------|
| {항목} | {결과} |
| **판정** | **{준비 완료|진행 중|차단}** — {1줄} |

---

## 2. ARRR 진행

| ARRR | Command | Test ID | 결과 |
|------|---------|---------|------|
| Ask ③ | `/red-test-plan` | {T?} | {설계 완료} |
| Ask ④ | `/red-skeleton` | {T?} | {FAILED 기대} |
| Respond | `/green-minimal` | {T?} | {PASSED} |
| Respond | `/golden-master` | {T?} | {matched yes/no} |
| Refine ⑦ | `/refactor-smell` | — | {P0 n건} |
| Refine ⑧ | `/refactor-safe` | {S?} | {PASS 유지} |

---

## 3. 핵심 산출물

| 파일 | 내용 |
|------|------|
| `{path}` | {1줄} |

---

## 4. pytest Gate

```text
python -m pytest tests/ -v → {N passed | FAIL — 차단}
```

---

## 5. 다음 단계

1. {다음 Command} — {Test ID}
2. {선택 항목}

---

## 9. 관련 문서

| 문서 | 설명 |
|------|------|
| [docs/PRD.md](../docs/PRD.md) | FR·범위 |
| [.cursorrules](../.cursorrules) | ECB·TDD |

---

*{본 문서 경로 — MagicSquare_xx Report NN}*
