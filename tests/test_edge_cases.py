"""Тесты: граничные случаи — мин/макс целых, границы пробелов (TEST-1)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestEdgeCases:
    """Проверяет поведение в граничных случаях."""

    def test_max_int(self) -> None:
        """Максимальное 32-битное знаковое целое сканируется корректно."""
        token = Scanner("2147483647").next_token()
        assert token.token_type == TokenType.INT_LITERAL
        assert token.literal == 2147483647

    def test_empty_source(self) -> None:
        """Пустой исходный код сразу создаёт EOF."""
        token = Scanner("").next_token()
        assert token.token_type == TokenType.END_OF_FILE

    def test_whitespace_only(self) -> None:
        """Исходный код, содержащий только пробелы, создаёт EOF."""
        token = Scanner("   \t\n  ").next_token()
        assert token.token_type == TokenType.END_OF_FILE

    def test_tokens_separated_by_tabs(self) -> None:
        """Табуляции работают как разделители пробелов."""
        scanner = Scanner("a\tb")
        t1 = scanner.next_token()
        t2 = scanner.next_token()
        assert t1.lexeme == "a"
        assert t2.lexeme == "b"

    def test_adjacent_delimiters(self) -> None:
        """Смежные разделители сканируются как отдельные токены."""
        scanner = Scanner("(){}")
        types = []
        for _ in range(4):
            types.append(scanner.next_token().token_type)
        assert types == [
            TokenType.LPAREN, TokenType.RPAREN,
            TokenType.LBRACE, TokenType.RBRACE,
        ]