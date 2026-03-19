"""Тесты: распознавание операторов, включая многосимвольные (TEST-1)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestOperators:
    """Проверяет корректное сканирование всех операторов."""

    def test_arithmetic_operators(self) -> None:
        """Все арифметические операторы распознаются."""
        ops = {"+": TokenType.PLUS, "-": TokenType.MINUS, "*": TokenType.STAR,
               "%": TokenType.PERCENT}
        for op, expected in ops.items():
            token = Scanner(op).next_token()
            assert token.token_type == expected, f"Ошибка для '{op}'"

    def test_slash_not_comment(self) -> None:
        """Одиночный '/', за которым нет символа комментария — это SLASH."""
        token = Scanner("/ x").next_token()
        assert token.token_type == TokenType.SLASH

    def test_relational_operators(self) -> None:
        """Все операторы сравнения (включая многосимвольные) распознаются."""
        ops = {"==": TokenType.EQUAL_EQUAL, "!=": TokenType.BANG_EQUAL,
               "<": TokenType.LESS, "<=": TokenType.LESS_EQUAL,
               ">": TokenType.GREATER, ">=": TokenType.GREATER_EQUAL}
        for op, expected in ops.items():
            scanner = Scanner(op + " ")
            token = scanner.next_token()
            assert token.token_type == expected, f"Ошибка для '{op}'"
            assert token.lexeme == op

    def test_logical_operators(self) -> None:
        """Логические операторы && || ! распознаются."""
        assert Scanner("&&").next_token().token_type == TokenType.AND
        assert Scanner("||").next_token().token_type == TokenType.OR
        assert Scanner("! x").next_token().token_type == TokenType.BANG

    def test_assignment_operators(self) -> None:
        """Операторы присваивания = += -= *= /= распознаются."""
        ops = {"= ": TokenType.ASSIGN, "+=": TokenType.PLUS_ASSIGN,
               "-=": TokenType.MINUS_ASSIGN, "*=": TokenType.STAR_ASSIGN,
               "/=": TokenType.SLASH_ASSIGN}
        for op_src, expected in ops.items():
            token = Scanner(op_src).next_token()
            assert token.token_type == expected, f"Ошибка для '{op_src.strip()}'"