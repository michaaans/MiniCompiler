"""Тесты: отслеживание позиций строк и столбцов (TEST-1, LEX-4)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestPositionTracking:
    """Проверяет точность номеров строк и столбцов."""

    def test_first_token_position(self) -> None:
        """Самый первый токен начинается в строке 1, столбце 1."""
        token = Scanner("x").next_token()
        assert token.line == 1
        assert token.column == 1

    def test_second_token_column(self) -> None:
        """Второй токен на той же строке имеет правильный столбец."""
        scanner = Scanner("x y")
        scanner.next_token()  # x в 1:1
        t2 = scanner.next_token()  # y в 1:3
        assert t2.line == 1
        assert t2.column == 3

    def test_newline_advances_line(self) -> None:
        """Токен после перевода строки находится на строке 2."""
        scanner = Scanner("x\ny")
        scanner.next_token()
        t2 = scanner.next_token()
        assert t2.line == 2
        assert t2.column == 1

    def test_windows_line_ending(self) -> None:
        """\\r\\n считается одним переводом строки."""
        scanner = Scanner("x\r\ny")
        scanner.next_token()
        t2 = scanner.next_token()
        assert t2.line == 2
        assert t2.column == 1

    def test_multiple_lines(self) -> None:
        """Отслеживание позиций на нескольких строках."""
        scanner = Scanner("a\nb\nc")
        t1 = scanner.next_token()
        t2 = scanner.next_token()
        t3 = scanner.next_token()
        assert (t1.line, t1.column) == (1, 1)
        assert (t2.line, t2.column) == (2, 1)
        assert (t3.line, t3.column) == (3, 1)

    def test_eof_position(self) -> None:
        """Токен EOF имеет правильную позицию."""
        scanner = Scanner("x")
        scanner.next_token()
        eof = scanner.next_token()
        assert eof.token_type == TokenType.END_OF_FILE
        assert eof.line == 1
        assert eof.column == 2