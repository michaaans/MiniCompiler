"""Тесты: обработка булевых литералов (TEST-1)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestBooleans:
    """Проверяет, что булевы ключевые слова несут корректные литеральные значения."""

    def test_true_literal(self) -> None:
        """'true' имеет литеральное значение True."""
        token = Scanner("true").next_token()
        assert token.token_type == TokenType.KW_TRUE
        assert token.literal is True

    def test_false_literal(self) -> None:
        """'false' имеет литеральное значение False."""
        token = Scanner("false").next_token()
        assert token.token_type == TokenType.KW_FALSE
        assert token.literal is False