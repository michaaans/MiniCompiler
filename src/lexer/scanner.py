"""Сканер (лексический анализатор) для MiniCompiler.

Преобразует текст исходного кода в поток объектов Token с точным
отслеживанием позиций (строка/столбец) и восстановлением после ошибок.
"""

from __future__ import annotations

from src.lexer.token_type import TokenType
from src.lexer.token import Token
from src.utils.error import LexerError


# Соответствие строк ключевых слов их типам токенов.
KEYWORDS: dict[str, TokenType] = {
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

# Односимвольные токены, распознаваемые немедленно.
SINGLE_CHAR_TOKENS: dict[str, TokenType] = {
    "(": TokenType.LPAREN,
    ")": TokenType.RPAREN,
    "{": TokenType.LBRACE,
    "}": TokenType.RBRACE,
    "[": TokenType.LBRACKET,
    "]": TokenType.RBRACKET,
    ";": TokenType.SEMICOLON,
    ",": TokenType.COMMA,
    ":": TokenType.COLON,
    "%": TokenType.PERCENT,
}


class Scanner:
    """Лексический анализатор, преобразующий исходный текст в токены.

    Сканер обрабатывает исходную строку посимвольно, создавая объекты
    Token с точной информацией о строке и столбце. Поддерживает
    предпросмотр (peek) и восстановление после ошибок — невалидные
    токены возвращаются как ERROR, но сканирование продолжается.

    Аргументы:
        source: Полная строка исходного кода для токенизации.
    """

    def __init__(self, source: str) -> None:
        """Инициализирует сканер исходным кодом.

        Аргументы:
            source: Строка исходного кода для токенизации.
        """
        self._source: str = source
        self._pos: int = 0
        self._line: int = 1
        self._column: int = 1
        self._errors: list[LexerError] = []
        self._peeked: Token | None = None

    # ------------------------------------------------------------------
    # Публичный интерфейс
    # ------------------------------------------------------------------

    def next_token(self) -> Token:
        """Продвигает сканер и возвращает следующий токен.

        Возвращает:
            Следующий Token из исходного кода. Возвращает END_OF_FILE,
            когда весь ввод обработан.
        """
        if self._peeked is not None:
            token = self._peeked
            self._peeked = None
            return token
        return self._scan_token()

    def peek_token(self) -> Token:
        """Предпросмотр следующего токена без продвижения сканера.

        Возвращает:
            Следующий Token, который вернул бы next_token().
        """
        if self._peeked is None:
            self._peeked = self._scan_token()
        return self._peeked

    def is_at_end(self) -> bool:
        """Проверяет, обработан ли весь ввод.

        Возвращает:
            True, если сканер достиг конца исходной строки.
        """
        return self._pos >= len(self._source)

    def get_line(self) -> int:
        """Возвращает текущий номер строки (начиная с 1).

        Возвращает:
            Номер строки текущей позиции сканера.
        """
        return self._line

    def get_column(self) -> int:
        """Возвращает текущий номер столбца (начиная с 1).

        Возвращает:
            Номер столбца текущей позиции сканера.
        """
        return self._column

    def get_errors(self) -> list[LexerError]:
        """Возвращает все ошибки лексера, собранные при сканировании.

        Возвращает:
            Список объектов LexerError.
        """
        return list(self._errors)

    # ------------------------------------------------------------------
    # Вспомогательные методы работы с символами
    # ------------------------------------------------------------------

    def _peek_char(self) -> str:
        """Возвращает текущий символ без продвижения.

        Возвращает:
            Символ на текущей позиции или '\\0' в конце ввода.
        """
        if self.is_at_end():
            return "\0"
        return self._source[self._pos]

    def _peek_next_char(self) -> str:
        """Возвращает символ после текущего без продвижения.

        Возвращает:
            Символ на позиции +1 или '\\0', если недоступен.
        """
        if self._pos + 1 >= len(self._source):
            return "\0"
        return self._source[self._pos + 1]

    def _advance(self) -> str:
        """Потребляет и возвращает текущий символ, обновляя позицию.

        Возвращает:
            Потреблённый символ.
        """
        ch = self._source[self._pos]
        self._pos += 1
        if ch == "\n":
            self._line += 1
            self._column = 1
        elif ch == "\r":
            # Обработка \r\n как одного перевода строки
            if self._pos < len(self._source) and self._source[self._pos] == "\n":
                self._pos += 1
            self._line += 1
            self._column = 1
        else:
            self._column += 1
        return ch

    def _match(self, expected: str) -> bool:
        """Потребляет текущий символ, если он совпадает с ожидаемым.

        Аргументы:
            expected: Ожидаемый символ.

        Возвращает:
            True, если символ был потреблён, False в противном случае.
        """
        if self.is_at_end() or self._source[self._pos] != expected:
            return False
        self._advance()
        return True

    # ------------------------------------------------------------------
    # Пробелы и комментарии
    # ------------------------------------------------------------------

    def _skip_whitespace_and_comments(self) -> None:
        """Пропускает пробельные символы и комментарии в исходном коде."""
        while not self.is_at_end():
            ch = self._peek_char()

            # Пробельные символы
            if ch in (" ", "\t", "\n", "\r"):
                self._advance()
                continue

            # Возможный комментарий
            if ch == "/":
                next_ch = self._peek_next_char()
                if next_ch == "/":
                    self._skip_line_comment()
                    continue
                if next_ch == "*":
                    self._skip_block_comment()
                    continue

            break

    def _skip_line_comment(self) -> None:
        """Пропускает однострочный комментарий от // до конца строки."""
        # Потребляем два символа '/'
        self._advance()
        self._advance()
        while not self.is_at_end() and self._peek_char() not in ("\n", "\r"):
            self._advance()

    def _skip_block_comment(self) -> None:
        """Пропускает блочный комментарий от /* до */.

        Записывает ошибку, если комментарий не закрыт.
        """
        start_line = self._line
        start_col = self._column
        # Потребляем '/*'
        self._advance()
        self._advance()

        while not self.is_at_end():
            if self._peek_char() == "*" and self._peek_next_char() == "/":
                self._advance()  # *
                self._advance()  # /
                return
            self._advance()

        # Незакрытый блочный комментарий
        error = LexerError(
            message="Незакрытый блочный комментарий",
            line=start_line,
            column=start_col,
        )
        self._errors.append(error)

    # ------------------------------------------------------------------
    # Сканирование токенов
    # ------------------------------------------------------------------

    def _scan_token(self) -> Token:
        """Сканирует и возвращает следующий токен из исходного кода.

        Возвращает:
            Объект Token. Для невалидного ввода создаются токены ERROR,
            и сканирование продолжается (восстановление после ошибок).
        """
        self._skip_whitespace_and_comments()

        if self.is_at_end():
            return Token(
                token_type=TokenType.END_OF_FILE,
                lexeme="",
                line=self._line,
                column=self._column,
            )

        start_line = self._line
        start_col = self._column
        ch = self._peek_char()

        # --- Односимвольные разделители / процент ---
        if ch in SINGLE_CHAR_TOKENS:
            self._advance()
            return Token(
                token_type=SINGLE_CHAR_TOKENS[ch],
                lexeme=ch,
                line=start_line,
                column=start_col,
            )

        # --- Операторы (могут быть многосимвольными) ---
        if ch in ("=", "!", "<", ">", "+", "-", "*", "/", "&", "|"):
            return self._scan_operator(start_line, start_col)

        # --- Числа ---
        if ch.isdigit():
            return self._scan_number(start_line, start_col)

        # --- Строки ---
        if ch == '"':
            return self._scan_string(start_line, start_col)

        # --- Идентификаторы / ключевые слова ---
        if ch.isalpha():
            return self._scan_identifier(start_line, start_col)

        # --- Невалидный символ ---
        self._advance()
        error = LexerError(
            message=f"Неожиданный символ '{ch}'",
            line=start_line,
            column=start_col,
        )
        self._errors.append(error)
        return Token(
            token_type=TokenType.ERROR,
            lexeme=ch,
            line=start_line,
            column=start_col,
        )

    # ------------------------------------------------------------------
    # Сканирование операторов
    # ------------------------------------------------------------------

    def _scan_operator(self, start_line: int, start_col: int) -> Token:
        """Сканирует одно- или многосимвольный оператор.

        Аргументы:
            start_line: Номер строки начала оператора.
            start_col: Номер столбца начала оператора.

        Возвращает:
            Token, представляющий распознанный оператор.
        """
        ch = self._advance()

        match ch:
            case "=":
                if self._match("="):
                    return self._make_token(TokenType.EQUAL_EQUAL, "==", start_line, start_col)
                return self._make_token(TokenType.ASSIGN, "=", start_line, start_col)

            case "!":
                if self._match("="):
                    return self._make_token(TokenType.BANG_EQUAL, "!=", start_line, start_col)
                return self._make_token(TokenType.BANG, "!", start_line, start_col)

            case "<":
                if self._match("="):
                    return self._make_token(TokenType.LESS_EQUAL, "<=", start_line, start_col)
                return self._make_token(TokenType.LESS, "<", start_line, start_col)

            case ">":
                if self._match("="):
                    return self._make_token(TokenType.GREATER_EQUAL, ">=", start_line, start_col)
                return self._make_token(TokenType.GREATER, ">", start_line, start_col)

            case "+":
                if self._match("="):
                    return self._make_token(TokenType.PLUS_ASSIGN, "+=", start_line, start_col)
                return self._make_token(TokenType.PLUS, "+", start_line, start_col)

            case "-":
                if self._match("="):
                    return self._make_token(TokenType.MINUS_ASSIGN, "-=", start_line, start_col)
                return self._make_token(TokenType.MINUS, "-", start_line, start_col)

            case "*":
                if self._match("="):
                    return self._make_token(TokenType.STAR_ASSIGN, "*=", start_line, start_col)
                return self._make_token(TokenType.STAR, "*", start_line, start_col)

            case "/":
                if self._match("="):
                    return self._make_token(TokenType.SLASH_ASSIGN, "/=", start_line, start_col)
                return self._make_token(TokenType.SLASH, "/", start_line, start_col)

            case "&":
                if self._match("&"):
                    return self._make_token(TokenType.AND, "&&", start_line, start_col)
                # Одиночный '&' — невалидный оператор
                error = LexerError(
                    message="Неожиданный символ '&' (возможно, вы имели в виду '&&'?)",
                    line=start_line,
                    column=start_col,
                )
                self._errors.append(error)
                return Token(
                    token_type=TokenType.ERROR,
                    lexeme="&",
                    line=start_line,
                    column=start_col,
                )

            case "|":
                if self._match("|"):
                    return self._make_token(TokenType.OR, "||", start_line, start_col)
                error = LexerError(
                    message="Неожиданный символ '|' (возможно, вы имели в виду '||'?)",
                    line=start_line,
                    column=start_col,
                )
                self._errors.append(error)
                return Token(
                    token_type=TokenType.ERROR,
                    lexeme="|",
                    line=start_line,
                    column=start_col,
                )

            case _:
                # Сюда не должны попасть при текущей логике вызова
                error = LexerError(
                    message=f"Неожиданный символ '{ch}'",
                    line=start_line,
                    column=start_col,
                )
                self._errors.append(error)
                return Token(
                    token_type=TokenType.ERROR,
                    lexeme=ch,
                    line=start_line,
                    column=start_col,
                )

    # ------------------------------------------------------------------
    # Сканирование чисел
    # ------------------------------------------------------------------

    def _scan_number(self, start_line: int, start_col: int) -> Token:
        """Сканирует целый или вещественный литерал.

        Аргументы:
            start_line: Номер строки начала числа.
            start_col: Номер столбца начала числа.

        Возвращает:
            Token типа INT_LITERAL или FLOAT_LITERAL.
        """
        number_chars: list[str] = []

        # Потребляем целую часть
        while not self.is_at_end() and self._peek_char().isdigit():
            number_chars.append(self._advance())

        # Проверяем дробную часть
        is_float = False
        if (
            not self.is_at_end()
            and self._peek_char() == "."
            and self._peek_next_char().isdigit()
        ):
            is_float = True
            number_chars.append(self._advance())  # потребляем '.'
            while not self.is_at_end() and self._peek_char().isdigit():
                number_chars.append(self._advance())

        lexeme = "".join(number_chars)

        if is_float:
            return Token(
                token_type=TokenType.FLOAT_LITERAL,
                lexeme=lexeme,
                line=start_line,
                column=start_col,
                literal=float(lexeme),
            )

        value = int(lexeme)
        return Token(
            token_type=TokenType.INT_LITERAL,
            lexeme=lexeme,
            line=start_line,
            column=start_col,
            literal=value,
        )

    # ------------------------------------------------------------------
    # Сканирование строк
    # ------------------------------------------------------------------

    def _scan_string(self, start_line: int, start_col: int) -> Token:
        """Сканирует строковый литерал в двойных кавычках.

        Аргументы:
            start_line: Номер строки начала строки.
            start_col: Номер столбца начала строки.

        Возвращает:
            Token типа STRING_LITERAL или ERROR, если строка не закрыта.
        """
        self._advance()  # потребляем открывающую '"'
        string_chars: list[str] = []

        while not self.is_at_end() and self._peek_char() != '"':
            if self._peek_char() in ("\n", "\r"):
                # Незакрытая строка на переводе строки
                lexeme = '"' + "".join(string_chars)
                error = LexerError(
                    message="Незакрытый строковый литерал",
                    line=start_line,
                    column=start_col,
                )
                self._errors.append(error)
                return Token(
                    token_type=TokenType.ERROR,
                    lexeme=lexeme,
                    line=start_line,
                    column=start_col,
                )
            string_chars.append(self._advance())

        if self.is_at_end():
            # Незакрытая строка в конце файла
            lexeme = '"' + "".join(string_chars)
            error = LexerError(
                message="Незакрытый строковый литерал",
                line=start_line,
                column=start_col,
            )
            self._errors.append(error)
            return Token(
                token_type=TokenType.ERROR,
                lexeme=lexeme,
                line=start_line,
                column=start_col,
            )

        self._advance()  # потребляем закрывающую '"'
        value = "".join(string_chars)
        lexeme = '"' + value + '"'
        return Token(
            token_type=TokenType.STRING_LITERAL,
            lexeme=lexeme,
            line=start_line,
            column=start_col,
            literal=value,
        )

    # ------------------------------------------------------------------
    # Сканирование идентификаторов / ключевых слов
    # ------------------------------------------------------------------

    def _scan_identifier(self, start_line: int, start_col: int) -> Token:
        """Сканирует идентификатор или ключевое слово.

        Аргументы:
            start_line: Номер строки начала идентификатора.
            start_col: Номер столбца начала идентификатора.

        Возвращает:
            Token ключевого слова, если лексема зарезервирована,
            иначе Token типа IDENTIFIER.
        """
        id_chars: list[str] = []

        while not self.is_at_end() and (
            self._peek_char().isalnum() or self._peek_char() == "_"
        ):
            id_chars.append(self._advance())

        lexeme = "".join(id_chars)

        # Проверка максимальной длины
        if len(lexeme) > 255:
            error = LexerError(
                message=f"Идентификатор превышает максимальную длину 255 символов (получено {len(lexeme)})",
                line=start_line,
                column=start_col,
            )
            self._errors.append(error)
            return Token(
                token_type=TokenType.ERROR,
                lexeme=lexeme,
                line=start_line,
                column=start_col,
            )

        # Ключевые слова
        token_type = KEYWORDS.get(lexeme)
        if token_type is not None:
            # Булевы литералы несут литеральное значение
            if token_type == TokenType.KW_TRUE:
                return Token(
                    token_type=TokenType.KW_TRUE,
                    lexeme=lexeme,
                    line=start_line,
                    column=start_col,
                    literal=True,
                )
            if token_type == TokenType.KW_FALSE:
                return Token(
                    token_type=TokenType.KW_FALSE,
                    lexeme=lexeme,
                    line=start_line,
                    column=start_col,
                    literal=False,
                )
            return Token(
                token_type=token_type,
                lexeme=lexeme,
                line=start_line,
                column=start_col,
            )

        return Token(
            token_type=TokenType.IDENTIFIER,
            lexeme=lexeme,
            line=start_line,
            column=start_col,
        )

    # ------------------------------------------------------------------
    # Вспомогательные методы
    # ------------------------------------------------------------------

    @staticmethod
    def _make_token(
        token_type: TokenType,
        lexeme: str,
        line: int,
        column: int,
    ) -> Token:
        """Создаёт Token без литерального значения.

        Аргументы:
            token_type: Тип токена.
            lexeme: Совпавший исходный текст.
            line: Номер строки начала.
            column: Номер столбца начала.

        Возвращает:
            Новый экземпляр Token.
        """
        return Token(
            token_type=token_type,
            lexeme=lexeme,
            line=line,
            column=column,
        )