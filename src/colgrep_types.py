from __future__ import annotations

from typing import Any

from pydantic import BaseModel


class ColgrepUnit(BaseModel):
    name: str
    qualified_name: str
    file: str
    line: int
    end_line: int
    language: str
    unit_type: str
    signature: str
    docstring: str | None = None
    parameters: list[Any] = []
    return_type: str | None = None
    extends: str | None = None
    parent_class: str | None = None
    calls: list[Any] = []
    called_by: list[Any] = []
    complexity: int
    has_loops: bool
    has_branches: bool
    has_error_handling: bool
    variables: list[Any] = []
    imports: list[str] = []
    code: str


class ColgrepResult(BaseModel):
    unit: ColgrepUnit
    score: float
