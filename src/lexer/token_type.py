"""Перечисление типов токенов для лексера MiniCompiler."""

from enum import Enum, auto


class TokenType(Enum):
    """Перечисление всех типов токенов, распознаваемых сканером.

    Категории:
        - Ключевые слова (KW_*)
        - Литералы (*_LITERAL)
        - Идентификаторы (IDENTIFIER)
        - Операторы (арифметические, сравнения, логические, присваивания)
        - Разделители (скобки, фигурные скобки, квадратные скобки, пунктуация)
        - Специальные (END_OF_FILE, ERROR)
    """

    # --- Ключевые слова ---
    KW_IF = auto()
    KW_ELSE = auto()
    KW_WHILE = auto()
    KW_FOR = auto()
    KW_INT = auto()
    KW_FLOAT = auto()
    KW_BOOL = auto()
    KW_RETURN = auto()
    KW_TRUE = auto()
    KW_FALSE = auto()
    KW_VOID = auto()
    KW_STRUCT = auto()
    KW_FN = auto()

    # --- Идентификаторы ---
    IDENTIFIER = auto()

    # --- Литералы ---
    INT_LITERAL = auto()
    FLOAT_LITERAL = auto()
    STRING_LITERAL = auto()

    # --- Арифметические операторы ---
    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()
    PERCENT = auto()

    # --- Операторы сравнения ---
    EQUAL_EQUAL = auto()
    BANG_EQUAL = auto()
    LESS = auto()
    LESS_EQUAL = auto()
    GREATER = auto()
    GREATER_EQUAL = auto()

    # --- Логические операторы ---
    AND = auto()
    OR = auto()
    BANG = auto()

    # --- Операторы присваивания ---
    ASSIGN = auto()
    PLUS_ASSIGN = auto()
    MINUS_ASSIGN = auto()
    STAR_ASSIGN = auto()
    SLASH_ASSIGN = auto()

    # --- Разделители ---
    LPAREN = auto()
    RPAREN = auto()
    LBRACE = auto()
    RBRACE = auto()
    LBRACKET = auto()
    RBRACKET = auto()
    SEMICOLON = auto()
    COMMA = auto()
    COLON = auto()

    # --- Специальные ---
    END_OF_FILE = auto()
    ERROR = auto()