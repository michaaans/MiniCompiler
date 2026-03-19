"""Тесты: каждый тип токена по отдельности (TEST-1)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestTokenTypesIndividually:
    """Проверяет, что сканер может создать каждый отдельный тип токена."""

    def _first_token(self, source: str) -> TokenType:
        """Возвращает тип первого токена в исходном коде.

        Аргументы:
            source: Строка исходного кода.

        Возвращает:
            TokenType первого отсканированного токена.
        """
        return Scanner(source).next_token().token_type

    # --- Ключевые слова ---
    def test_kw_if(self) -> None:
        """Ключевое слово 'if' создаёт KW_IF."""
        assert self._first_token("if") == TokenType.KW_IF

    def test_kw_else(self) -> None:
        """Ключевое слово 'else' создаёт KW_ELSE."""
        assert self._first_token("else") == TokenType.KW_ELSE

    def test_kw_while(self) -> None:
        """Ключевое слово 'while' создаёт KW_WHILE."""
        assert self._first_token("while") == TokenType.KW_WHILE

    def test_kw_for(self) -> None:
        """Ключевое слово 'for' создаёт KW_FOR."""
        assert self._first_token("for") == TokenType.KW_FOR

    def test_kw_int(self) -> None:
        """Ключевое слово 'int' создаёт KW_INT."""
        assert self._first_token("int") == TokenType.KW_INT

    def test_kw_float(self) -> None:
        """Ключевое слово 'float' создаёт KW_FLOAT."""
        assert self._first_token("float") == TokenType.KW_FLOAT

    def test_kw_bool(self) -> None:
        """Ключевое слово 'bool' создаёт KW_BOOL."""
        assert self._first_token("bool") == TokenType.KW_BOOL

    def test_kw_return(self) -> None:
        """Ключевое слово 'return' создаёт KW_RETURN."""
        assert self._first_token("return") == TokenType.KW_RETURN

    def test_kw_true(self) -> None:
        """Ключевое слово 'true' создаёт KW_TRUE."""
        assert self._first_token("true") == TokenType.KW_TRUE

    def test_kw_false(self) -> None:
        """Ключевое слово 'false' создаёт KW_FALSE."""
        assert self._first_token("false") == TokenType.KW_FALSE

    def test_kw_void(self) -> None:
        """Ключевое слово 'void' создаёт KW_VOID."""
        assert self._first_token("void") == TokenType.KW_VOID

    def test_kw_struct(self) -> None:
        """Ключевое слово 'struct' создаёт KW_STRUCT."""
        assert self._first_token("struct") == TokenType.KW_STRUCT

    def test_kw_fn(self) -> None:
        """Ключевое слово 'fn' создаёт KW_FN."""
        assert self._first_token("fn") == TokenType.KW_FN

    # --- Идентификатор ---
    def test_identifier(self) -> None:
        """Слово, не являющееся ключевым, создаёт IDENTIFIER."""
        assert self._first_token("myVar") == TokenType.IDENTIFIER

    # --- Литералы ---
    def test_int_literal(self) -> None:
        """Цифры создают INT_LITERAL."""
        assert self._first_token("42") == TokenType.INT_LITERAL

    def test_float_literal(self) -> None:
        """Цифры с точкой создают FLOAT_LITERAL."""
        assert self._first_token("3.14") == TokenType.FLOAT_LITERAL

    def test_string_literal(self) -> None:
        """Текст в кавычках создаёт STRING_LITERAL."""
        assert self._first_token('"hello"') == TokenType.STRING_LITERAL

    # --- Арифметические операторы ---
    def test_plus(self) -> None:
        """'+' создаёт PLUS."""
        assert self._first_token("+") == TokenType.PLUS

    def test_minus(self) -> None:
        """'-' создаёт MINUS."""
        assert self._first_token("-") == TokenType.MINUS

    def test_star(self) -> None:
        """'*' создаёт STAR."""
        assert self._first_token("*") == TokenType.STAR

    def test_slash(self) -> None:
        """'/' создаёт SLASH (когда за ним не следует '/' или '*')."""
        assert self._first_token("/ x") == TokenType.SLASH

    def test_percent(self) -> None:
        """'%' создаёт PERCENT."""
        assert self._first_token("%") == TokenType.PERCENT

    # --- Операторы сравнения ---
    def test_equal_equal(self) -> None:
        """'==' создаёт EQUAL_EQUAL."""
        assert self._first_token("==") == TokenType.EQUAL_EQUAL

    def test_bang_equal(self) -> None:
        """'!=' создаёт BANG_EQUAL."""
        assert self._first_token("!=") == TokenType.BANG_EQUAL

    def test_less(self) -> None:
        """'<' создаёт LESS."""
        assert self._first_token("<") == TokenType.LESS

    def test_less_equal(self) -> None:
        """'<=' создаёт LESS_EQUAL."""
        assert self._first_token("<=") == TokenType.LESS_EQUAL

    def test_greater(self) -> None:
        """'>' создаёт GREATER."""
        assert self._first_token(">") == TokenType.GREATER

    def test_greater_equal(self) -> None:
        """'>=' создаёт GREATER_EQUAL."""
        assert self._first_token(">=") == TokenType.GREATER_EQUAL

    # --- Логические операторы ---
    def test_and(self) -> None:
        """'&&' создаёт AND."""
        assert self._first_token("&&") == TokenType.AND

    def test_or(self) -> None:
        """'||' создаёт OR."""
        assert self._first_token("||") == TokenType.OR

    def test_bang(self) -> None:
        """'!' создаёт BANG."""
        assert self._first_token("! x") == TokenType.BANG

    # --- Операторы присваивания ---
    def test_assign(self) -> None:
        """'=' создаёт ASSIGN."""
        assert self._first_token("= x") == TokenType.ASSIGN

    def test_plus_assign(self) -> None:
        """'+=' создаёт PLUS_ASSIGN."""
        assert self._first_token("+=") == TokenType.PLUS_ASSIGN

    def test_minus_assign(self) -> None:
        """'-=' создаёт MINUS_ASSIGN."""
        assert self._first_token("-=") == TokenType.MINUS_ASSIGN

    def test_star_assign(self) -> None:
        """'*=' создаёт STAR_ASSIGN."""
        assert self._first_token("*=") == TokenType.STAR_ASSIGN

    def test_slash_assign(self) -> None:
        """'/=' создаёт SLASH_ASSIGN."""
        assert self._first_token("/=") == TokenType.SLASH_ASSIGN

    # --- Разделители ---
    def test_lparen(self) -> None:
        """'(' создаёт LPAREN."""
        assert self._first_token("(") == TokenType.LPAREN

    def test_rparen(self) -> None:
        """')' создаёт RPAREN."""
        assert self._first_token(")") == TokenType.RPAREN

    def test_lbrace(self) -> None:
        """'{' создаёт LBRACE."""
        assert self._first_token("{") == TokenType.LBRACE

    def test_rbrace(self) -> None:
        """'}' создаёт RBRACE."""
        assert self._first_token("}") == TokenType.RBRACE

    def test_lbracket(self) -> None:
        """'[' создаёт LBRACKET."""
        assert self._first_token("[") == TokenType.LBRACKET

    def test_rbracket(self) -> None:
        """']' создаёт RBRACKET."""
        assert self._first_token("]") == TokenType.RBRACKET

    def test_semicolon(self) -> None:
        """';' создаёт SEMICOLON."""
        assert self._first_token(";") == TokenType.SEMICOLON

    def test_comma(self) -> None:
        """',' создаёт COMMA."""
        assert self._first_token(",") == TokenType.COMMA

    def test_colon(self) -> None:
        """':' создаёт COLON."""
        assert self._first_token(":") == TokenType.COLON

    # --- Специальные ---
    def test_eof(self) -> None:
        """Пустой ввод создаёт END_OF_FILE."""
        assert self._first_token("") == TokenType.END_OF_FILE