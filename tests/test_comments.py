"""Тесты: обработка комментариев (TEST-1)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestComments:
    """Проверяет, что комментарии корректно пропускаются."""

    def test_line_comment_skipped(self) -> None:
        """Однострочный комментарий игнорируется."""
        scanner = Scanner("// комментарий\nx")
        token = scanner.next_token()
        assert token.token_type == TokenType.IDENTIFIER
        assert token.lexeme == "x"

    def test_block_comment_skipped(self) -> None:
        """Блочный комментарий игнорируется."""
        scanner = Scanner("/* блок */ y")
        token = scanner.next_token()
        assert token.token_type == TokenType.IDENTIFIER
        assert token.lexeme == "y"

    def test_multiline_block_comment(self) -> None:
        """Многострочный блочный комментарий игнорируется."""
        scanner = Scanner("/* строка1\nстрока2\n*/ z")
        token = scanner.next_token()
        assert token.token_type == TokenType.IDENTIFIER
        assert token.lexeme == "z"

    def test_unterminated_block_comment_error(self) -> None:
        """Незакрытый блочный комментарий создаёт ошибку."""
        scanner = Scanner("/* незакрытый")
        scanner.next_token()  # EOF
        errors = scanner.get_errors()
        assert len(errors) >= 1
        assert "Незакрытый" in errors[0].message