"""Тесты: публичный интерфейс сканера (LEX-2)."""

from src.lexer.scanner import Scanner
from src.lexer.token_type import TokenType


class TestScannerInterface:
    """Проверяет контракт публичного API сканера."""

    def test_peek_does_not_advance(self) -> None:
        """peek_token() возвращает один и тот же токен при повторных вызовах."""
        scanner = Scanner("x y")
        t1 = scanner.peek_token()
        t2 = scanner.peek_token()
        assert t1.lexeme == t2.lexeme == "x"

    def test_peek_then_next(self) -> None:
        """peek_token() затем next_token() возвращают один и тот же токен."""
        scanner = Scanner("x y")
        peeked = scanner.peek_token()
        consumed = scanner.next_token()
        assert peeked.lexeme == consumed.lexeme == "x"

    def test_is_at_end_false(self) -> None:
        """is_at_end() возвращает False, когда есть необработанный ввод."""
        scanner = Scanner("x")
        assert scanner.is_at_end() is False

    def test_is_at_end_true(self) -> None:
        """is_at_end() возвращает True, когда весь ввод обработан."""
        scanner = Scanner("")
        assert scanner.is_at_end() is True

    def test_get_line(self) -> None:
        """get_line() отражает текущую позицию."""
        scanner = Scanner("x\ny")
        assert scanner.get_line() == 1
        scanner.next_token() # потребляем 'x'
        assert scanner.get_line() == 1
        scanner.next_token()  # потребляет 'y' (и \n в процессе пропуска пробелов)
        assert scanner.get_line() == 2

    def test_get_column(self) -> None:
        """get_column() отражает текущую позицию."""
        scanner = Scanner("ab cd")
        assert scanner.get_column() == 1
        scanner.next_token()  # "ab"
        assert scanner.get_column() == 3  # после 'b' столбец = 3