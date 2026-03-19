"""Тесты: обработка ошибок и восстановление (TEST-1, LEX-5)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestErrors:
    """Проверяет сообщения об ошибках и восстановление после них."""

    def test_invalid_character(self) -> None:
        """Невалидный символ создаёт токен ERROR."""
        scanner = Scanner("@")
        token = scanner.next_token()
        assert token.token_type == TokenType.ERROR
        assert token.lexeme == "@"

    def test_error_has_position(self) -> None:
        """Токены ошибок содержат правильные строку и столбец."""
        scanner = Scanner("x @")
        scanner.next_token()  # x
        err = scanner.next_token()
        assert err.token_type == TokenType.ERROR
        assert err.line == 1
        assert err.column == 3

    def test_error_recovery_continues(self) -> None:
        """После ошибки сканирование продолжается с следующего валидного токена."""
        scanner = Scanner("x @ y")
        t1 = scanner.next_token()
        assert t1.token_type == TokenType.IDENTIFIER
        t2 = scanner.next_token()
        assert t2.token_type == TokenType.ERROR
        t3 = scanner.next_token()
        assert t3.token_type == TokenType.IDENTIFIER
        assert t3.lexeme == "y"

    def test_unterminated_string_error_message(self) -> None:
        """Незакрытая строка создаёт понятное сообщение об ошибке."""
        scanner = Scanner('"abc')
        scanner.next_token()
        errors = scanner.get_errors()
        assert len(errors) >= 1
        assert "Незакрытый" in errors[0].message

    def test_unterminated_block_comment_error_message(self) -> None:
        """Незакрытый блочный комментарий создаёт понятное сообщение об ошибке."""
        scanner = Scanner("/* упс")
        scanner.next_token()
        errors = scanner.get_errors()
        assert len(errors) >= 1
        assert "Незакрытый" in errors[0].message

    def test_single_ampersand_error(self) -> None:
        """Одиночный '&' (не '&&') создаёт токен ERROR."""
        scanner = Scanner("& x")
        token = scanner.next_token()
        assert token.token_type == TokenType.ERROR

    def test_single_pipe_error(self) -> None:
        """Одиночный '|' (не '||') создаёт токен ERROR."""
        scanner = Scanner("| x")
        token = scanner.next_token()
        assert token.token_type == TokenType.ERROR

    def test_error_list_populated(self) -> None:
        """get_errors() возвращает все собранные ошибки."""
        scanner = Scanner("@ # $")
        while scanner.next_token().token_type != TokenType.END_OF_FILE:
            pass
        assert len(scanner.get_errors()) == 3

    def test_multiple_errors_have_positions(self) -> None:
        """Каждая ошибка содержит точную информацию о строке/столбце."""
        scanner = Scanner("@\n#")
        while scanner.next_token().token_type != TokenType.END_OF_FILE:
            pass
        errors = scanner.get_errors()
        assert errors[0].line == 1
        assert errors[1].line == 2