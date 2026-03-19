"""Тесты: файловые тесты с валидными данными (TEST-2)."""

import os
from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType

VALID_DIR = os.path.join(os.path.dirname(__file__), "lexer", "valid")


def _tokenize_file(filename: str) -> list:
    """Токенизирует файл и возвращает список токенов.

    Аргументы:
        filename: Имя файла в директории валидных тестов.

    Возвращает:
        Список объектов Token.
    """
    filepath = os.path.join(VALID_DIR, filename)
    with open(filepath, "r", encoding="utf-8") as f:
        source = f.read()
    scanner = Scanner(source)
    tokens = []
    while True:
        token = scanner.next_token()
        tokens.append(token)
        if token.token_type == TokenType.END_OF_FILE:
            break
    return tokens


class TestFileBasedValid:
    """Проверяет, что валидные исходные файлы не создают токенов ERROR."""

    def test_identifiers_file(self) -> None:
        """test_identifiers.src создаёт только токены IDENTIFIER и EOF."""
        tokens = _tokenize_file("test_identifiers.src")
        for t in tokens:
            assert t.token_type in (TokenType.IDENTIFIER, TokenType.END_OF_FILE)

    def test_numbers_file(self) -> None:
        """test_numbers.src создаёт только числовые литералы и EOF."""
        tokens = _tokenize_file("test_numbers.src")
        for t in tokens:
            assert t.token_type in (
                TokenType.INT_LITERAL, TokenType.FLOAT_LITERAL, TokenType.END_OF_FILE
            )

    def test_keywords_file(self) -> None:
        """test_keywords.src создаёт только ключевые слова и EOF."""
        tokens = _tokenize_file("test_keywords.src")
        keyword_types = {tt for tt in TokenType if tt.name.startswith("KW_")}
        keyword_types.add(TokenType.END_OF_FILE)
        for t in tokens:
            assert t.token_type in keyword_types, f"Неожиданный {t.token_type} для '{t.lexeme}'"

    def test_operators_file(self) -> None:
        """test_operators.src не создаёт токенов ERROR."""
        tokens = _tokenize_file("test_operators.src")
        for t in tokens:
            assert t.token_type != TokenType.ERROR, f"Неожиданная ошибка для '{t.lexeme}'"

    def test_comments_file(self) -> None:
        """test_comments.src создаёт только токены IDENTIFIER и EOF."""
        tokens = _tokenize_file("test_comments.src")
        for t in tokens:
            assert t.token_type in (TokenType.IDENTIFIER, TokenType.END_OF_FILE), \
                f"Неожиданный {t.token_type} для '{t.lexeme}'"