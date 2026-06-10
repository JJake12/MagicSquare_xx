from dataclasses import dataclass
from typing import Literal

GRID_SIZE = 4
MAGIC_SUM = 34

Status = Literal["pass", "fail", "incomplete"]

LINE_IDS: tuple[str, ...] = (
    "row:0",
    "row:1",
    "row:2",
    "row:3",
    "col:0",
    "col:1",
    "col:2",
    "col:3",
    "diag:main",
    "diag:anti",
)


@dataclass(frozen=True)
class FailedLine:
    id: str
    sum: int
    expected: int = MAGIC_SUM


@dataclass(frozen=True)
class ValidationResult:
    status: Status
    failed_lines: list[FailedLine]


def validate_lines(grid: list[list[int]]) -> ValidationResult:
    ...
