"""Тесты: смешанные последовательности токенов (TEST-1, TEST-5)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestMixedSequences:
    """Проверяет корректную токенизацию реалистичного смешанного кода."""

    def test_variable_declaration(self) -> None:
        """'int x = 42;' токенизируется корректно."""
        scanner = Scanner("int x = 42;")
        types = []
        while True:
            token = scanner.next_token()
            types.append(token.token_type)
            if token.token_type == TokenType.END_OF_FILE:
                break
        assert types == [
            TokenType.KW_INT,
            TokenType.IDENTIFIER,
            TokenType.ASSIGN,
            TokenType.INT_LITERAL,
            TokenType.SEMICOLON,
            TokenType.END_OF_FILE,
        ]

    def test_function_definition(self) -> None:
        """'fn main() {}' токенизируется корректно."""
        scanner = Scanner("fn main() {}")
        expected = [
            TokenType.KW_FN,
            TokenType.IDENTIFIER,
            TokenType.LPAREN,
            TokenType.RPAREN,
            TokenType.LBRACE,
            TokenType.RBRACE,
            TokenType.END_OF_FILE,
        ]
        actual = []
        while True:
            token = scanner.next_token()
            actual.append(token.token_type)
            if token.token_type == TokenType.END_OF_FILE:
                break
        assert actual == expected

    def test_if_statement(self) -> None:
        """'if (x == 0) { return true; }' токенизируется корректно."""
        source = "if (x == 0) { return true; }"
        scanner = Scanner(source)
        expected = [
            TokenType.KW_IF,
            TokenType.LPAREN,
            TokenType.IDENTIFIER,
            TokenType.EQUAL_EQUAL,
            TokenType.INT_LITERAL,
            TokenType.RPAREN,
            TokenType.LBRACE,
            TokenType.KW_RETURN,
            TokenType.KW_TRUE,
            TokenType.SEMICOLON,
            TokenType.RBRACE,
            TokenType.END_OF_FILE,
        ]
        actual = []
        while True:
            token = scanner.next_token()
            actual.append(token.token_type)
            if token.token_type == TokenType.END_OF_FILE:
                break
        assert actual == expected

    def test_expression_with_operators(self) -> None:
        """'a + b * c - d / e % f' токенизируется корректно."""
        scanner = Scanner("a + b * c - d / e % f")
        expected_types = [
            TokenType.IDENTIFIER, TokenType.PLUS,
            TokenType.IDENTIFIER, TokenType.STAR,
            TokenType.IDENTIFIER, TokenType.MINUS,
            TokenType.IDENTIFIER, TokenType.SLASH,
            TokenType.IDENTIFIER, TokenType.PERCENT,
            TokenType.IDENTIFIER, TokenType.END_OF_FILE,
        ]
        actual = []
        while True:
            token = scanner.next_token()
            actual.append(token.token_type)
            if token.token_type == TokenType.END_OF_FILE:
                break
        assert actual == expected_types