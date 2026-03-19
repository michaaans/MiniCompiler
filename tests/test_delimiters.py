"""Тесты: распознавание разделителей (TEST-1)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


DELIMITER_MAP = {
    "(": TokenType.LPAREN,
    ")": TokenType.RPAREN,
    "{": TokenType.LBRACE,
    "}": TokenType.RBRACE,
    "[": TokenType.LBRACKET,
    "]": TokenType.RBRACKET,
    ";": TokenType.SEMICOLON,
    ",": TokenType.COMMA,
    ":": TokenType.COLON,
}


class TestDelimiters:
    """Проверяет корректное распознавание всех разделителей."""

    def test_all_delimiters(self) -> None:
        """Каждый символ-разделитель создаёт правильный тип токена."""
        for ch, expected in DELIMITER_MAP.items():
            token = Scanner(ch).next_token()
            assert token.token_type == expected, f"Ошибка для '{ch}'"
            assert token.lexeme == ch