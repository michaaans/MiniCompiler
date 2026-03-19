"""Тесты: различные стили переводов строк (TEST-5)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestLineEndings:
    """Проверяет корректную обработку разных стилей переводов строк."""

    def test_unix_line_endings(self) -> None:
        """Unix-переводы строк (\\n) обрабатываются корректно."""
        scanner = Scanner("a\nb\nc")
        tokens = []
        while True:
            t = scanner.next_token()
            tokens.append(t)
            if t.token_type == TokenType.END_OF_FILE:
                break
        assert tokens[0].line == 1
        assert tokens[1].line == 2
        assert tokens[2].line == 3

    def test_windows_line_endings(self) -> None:
        """Windows-переводы строк (\\r\\n) обрабатываются корректно."""
        scanner = Scanner("a\r\nb\r\nc")
        tokens = []
        while True:
            t = scanner.next_token()
            tokens.append(t)
            if t.token_type == TokenType.END_OF_FILE:
                break
        assert tokens[0].line == 1
        assert tokens[1].line == 2
        assert tokens[2].line == 3

    def test_old_mac_line_endings(self) -> None:
        """Старые Mac-переводы строк (\\r) обрабатываются корректно."""
        scanner = Scanner("a\rb\rc")
        tokens = []
        while True:
            t = scanner.next_token()
            tokens.append(t)
            if t.token_type == TokenType.END_OF_FILE:
                break
        assert tokens[0].line == 1
        assert tokens[1].line == 2
        assert tokens[2].line == 3

    def test_mixed_line_endings(self) -> None:
        """Смешанные \\n и \\r\\n обрабатываются в одном файле."""
        scanner = Scanner("a\nb\r\nc")
        tokens = []
        while True:
            t = scanner.next_token()
            tokens.append(t)
            if t.token_type == TokenType.END_OF_FILE:
                break
        assert tokens[0].line == 1
        assert tokens[1].line == 2
        assert tokens[2].line == 3