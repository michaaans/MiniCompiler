"""Тесты: файловые тесты с невалидными данными (TEST-2)."""

import os
from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType

INVALID_DIR = os.path.join(os.path.dirname(__file__), "lexer", "invalid")


def _tokenize_file(filename: str) -> tuple:
    """Токенизирует файл и возвращает токены и ошибки.

    Аргументы:
        filename: Имя файла в директории невалидных тестов.

    Возвращает:
        Кортеж (список токенов, список ошибок).
    """
    filepath = os.path.join(INVALID_DIR, filename)
    with open(filepath, "r", encoding="utf-8") as f:
        source = f.read()
    scanner = Scanner(source)
    tokens = []
    while True:
        token = scanner.next_token()
        tokens.append(token)
        if token.token_type == TokenType.END_OF_FILE:
            break
    return tokens, scanner.get_errors()


class TestFileBasedInvalid:
    """Проверяет, что невалидные исходные файлы создают соответствующие ошибки."""

    def test_invalid_char_file(self) -> None:
        """test_invalid_char.src создаёт хотя бы один токен ERROR."""
        tokens, errors = _tokenize_file("test_invalid_char.src")
        error_tokens = [t for t in tokens if t.token_type == TokenType.ERROR]
        assert len(error_tokens) >= 1
        assert len(errors) >= 1

    def test_unterminated_string_file(self) -> None:
        """test_unterminated_string.src создаёт ошибку незакрытой строки."""
        tokens, errors = _tokenize_file("test_unterminated_string.src")
        error_tokens = [t for t in tokens if t.token_type == TokenType.ERROR]
        assert len(error_tokens) >= 1
        assert any("Незакрытый" in e.message for e in errors)

    def test_malformed_number_file(self) -> None:
        """test_malformed_number.src: '123abc' сканируется как INT + IDENTIFIER."""
        tokens, _ = _tokenize_file("test_malformed_number.src")
        # 123 — это INT_LITERAL, abc — IDENTIFIER, оба валидны по отдельности
        types = [t.token_type for t in tokens if t.token_type != TokenType.END_OF_FILE]
        assert TokenType.INT_LITERAL in types
        assert TokenType.IDENTIFIER in types