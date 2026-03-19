"""Тесты: ожидаемый формат вывода (TEST-3)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestOutputFormat:
    """Проверяет, что форматированный вывод токенов соответствует спецификации."""

    def test_keyword_format(self) -> None:
        """Формат токена ключевого слова: СТРОКА:СТОЛБЕЦ ТИП_ТОКЕНА \"ЛЕКСЕМА\"."""
        token = Scanner("if").next_token()
        assert token.format() == '1:1 KW_IF "if"'

    def test_identifier_format(self) -> None:
        """Формат токена идентификатора."""
        token = Scanner("x").next_token()
        assert token.format() == '1:1 IDENTIFIER "x"'

    def test_int_literal_format(self) -> None:
        """Целый литерал включает литеральное значение."""
        token = Scanner("42").next_token()
        assert token.format() == '1:1 INT_LITERAL "42" 42'

    def test_float_literal_format(self) -> None:
        """Вещественный литерал включает литеральное значение."""
        token = Scanner("3.14").next_token()
        assert token.format() == '1:1 FLOAT_LITERAL "3.14" 3.14'

    def test_string_literal_format(self) -> None:
        """Строковый литерал включает литеральное значение."""
        token = Scanner('"hi"').next_token()
        assert token.format() == '1:1 STRING_LITERAL "\"hi\"" hi'

    def test_eof_format(self) -> None:
        """Формат токена EOF."""
        token = Scanner("").next_token()
        assert token.format() == '1:1 END_OF_FILE ""'

    def test_delimiter_format(self) -> None:
        """Формат токена разделителя."""
        token = Scanner("(").next_token()
        assert token.format() == '1:1 LPAREN "("'

    def test_multiline_output(self) -> None:
        """Полный пример из спецификации."""
        source = "fn main() {\n    int counter = 42;\n}"
        scanner = Scanner(source)
        lines = []
        while True:
            token = scanner.next_token()
            lines.append(token.format())
            if token.token_type == TokenType.END_OF_FILE:
                break
        expected_lines = [
            '1:1 KW_FN "fn"',
            '1:4 IDENTIFIER "main"',
            '1:8 LPAREN "("',
            '1:9 RPAREN ")"',
            '1:11 LBRACE "{"',
            '2:5 KW_INT "int"',
            '2:9 IDENTIFIER "counter"',
            '2:17 ASSIGN "="',
            '2:19 INT_LITERAL "42" 42',
            '2:21 SEMICOLON ";"',
            '3:1 RBRACE "}"',
        ]
        # Проверяем токены до EOF
        for i, expected in enumerate(expected_lines):
            assert lines[i] == expected, f"Строка {i}: ожидалось '{expected}', получено '{lines[i]}'"