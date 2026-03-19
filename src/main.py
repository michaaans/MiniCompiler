"""Точка входа для CLI MiniCompiler."""

from __future__ import annotations

import argparse
import sys

from src.lexer.scanner import Scanner


def main() -> None:
    """Разбирает аргументы командной строки и выполняет запрошенную команду."""
    parser = argparse.ArgumentParser(
        prog="compiler",
        description="MiniCompiler — мини-компилятор для упрощённого C-подобного языка.",
    )
    subparsers = parser.add_subparsers(dest="command", help="Доступные команды")

    # --- Команда lex ---
    lex_parser = subparsers.add_parser("lex", help="Токенизировать исходный файл")
    lex_parser.add_argument(
        "--input",
        required=True,
        help="Путь к исходному файлу",
    )
    lex_parser.add_argument(
        "--output",
        default=None,
        help="Путь к выходному файлу токенов (по умолчанию: stdout)",
    )

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(1)

    if args.command == "lex":
        run_lexer(args.input, args.output)


def run_lexer(input_path: str, output_path: str | None) -> None:
    """Читает исходный файл, токенизирует его и выводит поток токенов.

    Аргументы:
        input_path: Путь к исходному файлу для токенизации.
        output_path: Путь для записи вывода токенов или None для stdout.
    """
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            source = f.read()
    except FileNotFoundError:
        print(f"Ошибка: Файл не найден: {input_path}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"Ошибка: Не удалось прочитать файл: {e}", file=sys.stderr)
        sys.exit(1)

    scanner = Scanner(source)
    lines: list[str] = []

    while True:
        token = scanner.next_token()
        lines.append(token.format())
        if token.token_type.name == "END_OF_FILE":
            break

    output_text = "\n".join(lines) + "\n"

    # Выводим ошибки в stderr
    for error in scanner.get_errors():
        print(error.format(), file=sys.stderr)

    if output_path is not None:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(output_text)
    else:
        sys.stdout.write(output_text)


if __name__ == "__main__":
    main()