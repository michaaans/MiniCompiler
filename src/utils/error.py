"""Типы ошибок для лексера MiniCompiler."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LexerError:
    """Представляет ошибку лексического анализа с указанием позиции в исходном коде.

    Атрибуты:
        message: Человекочитаемое описание ошибки.
        line: Номер строки (начиная с 1), где произошла ошибка.
        column: Номер столбца (начиная с 1), где произошла ошибка.
    """

    message: str
    line: int
    column: int

    def format(self) -> str:
        """Форматирует ошибку для отображения.

        Возвращает:
            Отформатированную строку с информацией о позиции.
        """
        return f"Ошибка в {self.line}:{self.column}: {self.message}"

    def __str__(self) -> str:
        """Возвращает отформатированную строку ошибки."""
        return self.format()