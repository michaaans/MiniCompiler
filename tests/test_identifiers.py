"""Тесты: распознавание идентификаторов и граничные случаи (TEST-1)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestIdentifiers:
    """Проверяет корректное сканирование идентификаторов."""

    def test_simple_identifier(self) -> None:
        """Простой буквенный идентификатор распознаётся."""
        token = Scanner("abc").next_token()
        assert token.token_type == TokenType.IDENTIFIER
        assert token.lexeme == "abc"

    def test_identifier_with_digits(self) -> None:
        """Идентификатор может содержать цифры (не в начале)."""
        token = Scanner("var1").next_token()
        assert token.token_type == TokenType.IDENTIFIER
        assert token.lexeme == "var1"

    def test_identifier_with_underscore(self) -> None:
        """Идентификатор может содержать подчёркивания."""
        token = Scanner("my_var").next_token()
        assert token.token_type == TokenType.IDENTIFIER
        assert token.lexeme == "my_var"

    def test_single_letter(self) -> None:
        """Одна буква — валидный идентификатор."""
        token = Scanner("x").next_token()
        assert token.token_type == TokenType.IDENTIFIER
        assert token.lexeme == "x"

    def test_case_sensitive(self) -> None:
        """Идентификаторы чувствительны к регистру."""
        scanner = Scanner("Foo foo")
        t1 = scanner.next_token()
        t2 = scanner.next_token()
        assert t1.lexeme == "Foo"
        assert t2.lexeme == "foo"
        assert t1.lexeme != t2.lexeme

    def test_identifier_not_keyword(self) -> None:
        """Идентификатор, начинающийся как ключевое слово, но длиннее — не ключевое слово."""
        token = Scanner("integer").next_token()
        assert token.token_type == TokenType.IDENTIFIER
        assert token.lexeme == "integer"

    def test_max_length_identifier(self) -> None:
        """Идентификатор длиной ровно 255 символов — валиден."""
        name = "a" * 255
        token = Scanner(name).next_token()
        assert token.token_type == TokenType.IDENTIFIER
        assert len(token.lexeme) == 255

    def test_over_max_length_identifier(self) -> None:
        """Идентификатор длиннее 255 символов создаёт ERROR."""
        name = "a" * 256
        token = Scanner(name).next_token()
        assert token.token_type == TokenType.ERROR