"""Структура данных токена для лексера MiniCompiler."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Union

from src.lexer.token_type import TokenType


@dataclass(frozen=True)
class Token:
    """Представляет один лексический токен.

    Атрибуты:
        token_type: Категория (тип) токена.
        lexeme: Исходный текст, соответствующий токену.
        line: Номер строки (начиная с 1), где начинается токен.
        column: Номер столбца (начиная с 1), где начинается токен.
        literal: Разобранное литеральное значение (int, float, str, bool) или None.
    """

    token_type: TokenType
    lexeme: str
    line: int
    column: int
    literal: Union[int, float, str, bool, None] = None

    def format(self) -> str:
        """Форматирует токен в требуемый выходной формат.

        Возвращает:
            Строку вида: СТРОКА:СТОЛБЕЦ ТИП_ТОКЕНА "ЛЕКСЕМА" [ЛИТЕРАЛЬНОЕ_ЗНАЧЕНИЕ]
        """
        base = f'{self.line}:{self.column} {self.token_type.name} "{self.lexeme}"'
        if self.literal is not None:
            return f"{base} {self.literal}"
        return base

    def __str__(self) -> str:
        """Возвращает отформатированное строковое представление токена."""
        return self.format()