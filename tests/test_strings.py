"""Тесты: распознавание строковых литералов (TEST-1)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestStrings:
    """Проверяет сканирование строковых литералов."""

    def test_simple_string(self) -> None:
        """Простая строка в кавычках распознаётся."""
        token = Scanner('"hello"').next_token()
        assert token.token_type == TokenType.STRING_LITERAL
        assert token.literal == "hello"
        assert token.lexeme == '"hello"'

    def test_empty_string(self) -> None:
        """Пустая строка — валидна."""
        token = Scanner('""').next_token()
        assert token.token_type == TokenType.STRING_LITERAL
        assert token.literal == ""

    def test_string_with_spaces(self) -> None:
        """Строка может содержать пробелы."""
        token = Scanner('"hello world"').next_token()
        assert token.literal == "hello world"

    def test_unterminated_string_newline(self) -> None:
        """Строка, оборванная переводом строки — ошибка."""
        token = Scanner('"hello\n').next_token()
        assert token.token_type == TokenType.ERROR

    def test_unterminated_string_eof(self) -> None:
        """Строка, не закрытая до конца файла — ошибка."""
        token = Scanner('"hello').next_token()
        assert token.token_type == TokenType.ERROR