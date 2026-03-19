"""Тесты: распознавание целых и вещественных литералов (TEST-1)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestNumbers:
    """Проверяет корректное сканирование числовых литералов."""

    def test_zero(self) -> None:
        """Цифра 0 — валидный целый литерал."""
        token = Scanner("0").next_token()
        assert token.token_type == TokenType.INT_LITERAL
        assert token.literal == 0

    def test_simple_integer(self) -> None:
        """Простой целый литерал сканируется корректно."""
        token = Scanner("42").next_token()
        assert token.token_type == TokenType.INT_LITERAL
        assert token.literal == 42

    def test_large_integer(self) -> None:
        """Большое целое число в диапазоне 32-бит — валидно."""
        token = Scanner("2147483647").next_token()
        assert token.token_type == TokenType.INT_LITERAL
        assert token.literal == 2147483647

    def test_simple_float(self) -> None:
        """Простой вещественный литерал сканируется корректно."""
        token = Scanner("3.14").next_token()
        assert token.token_type == TokenType.FLOAT_LITERAL
        assert token.literal == 3.14

    def test_float_leading_zero(self) -> None:
        """Вещественное число вида 0.5 — валидно."""
        token = Scanner("0.5").next_token()
        assert token.token_type == TokenType.FLOAT_LITERAL
        assert token.literal == 0.5

    def test_integer_lexeme(self) -> None:
        """Лексема целого литерала — строка цифр."""
        token = Scanner("123").next_token()
        assert token.lexeme == "123"

    def test_float_lexeme(self) -> None:
        """Лексема вещественного литерала включает точку."""
        token = Scanner("1.0").next_token()
        assert token.lexeme == "1.0"