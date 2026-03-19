"""Тесты: распознавание ключевых слов (TEST-1)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


EXPECTED_KEYWORDS = {
    "if": TokenType.KW_IF,
    "else": TokenType.KW_ELSE,
    "while": TokenType.KW_WHILE,
    "for": TokenType.KW_FOR,
    "int": TokenType.KW_INT,
    "float": TokenType.KW_FLOAT,
    "bool": TokenType.KW_BOOL,
    "return": TokenType.KW_RETURN,
    "true": TokenType.KW_TRUE,
    "false": TokenType.KW_FALSE,
    "void": TokenType.KW_VOID,
    "struct": TokenType.KW_STRUCT,
    "fn": TokenType.KW_FN,
}


class TestKeywords:
    """Проверяет корректное распознавание всех ключевых слов."""

    def test_all_keywords(self) -> None:
        """Каждое ключевое слово из спецификации соответствует своему типу токена."""
        for kw, expected_type in EXPECTED_KEYWORDS.items():
            token = Scanner(kw).next_token()
            assert token.token_type == expected_type, f"Ошибка для ключевого слова '{kw}'"
            assert token.lexeme == kw

    def test_keyword_distinguished_from_identifier(self) -> None:
        """Ключевое слово с дополнительными символами становится идентификатором."""
        token = Scanner("iffy").next_token()
        assert token.token_type == TokenType.IDENTIFIER

    def test_true_has_literal(self) -> None:
        """'true' несёт литеральное значение True."""
        token = Scanner("true").next_token()
        assert token.literal is True

    def test_false_has_literal(self) -> None:
        """'false' несёт литеральное значение False."""
        token = Scanner("false").next_token()
        assert token.literal is False