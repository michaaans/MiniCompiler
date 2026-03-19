# MiniCompiler

Мини-компилятор для упрощённого C-подобного языка программирования, написанный на Python 3.10+.

## Зависимости

- Python 3.10+
- pytest

## Спецификация языка

Полная лексическая грамматика описана в [docs/language_spec.md](docs/language_spec.md).

## Установка

```bash
# Клонируйте репозиторий
git clone https://github.com/michaaans/MiniCompiler.git
cd MiniCompiler

# Создайте виртуальное окружение
python3 -m venv venv

# Активируйте (linux)
source venv/bin/activate

# 1. Установите проект в режиме разработки
pip install -e .

# или 

# 2. Установить проект в режиме разработки ВМЕСТЕ С pytest
pip install -e ".[test]"
```

## Использование

### Создайте файл examples/hello.src:

```text
fn main(){
    int counter = 42;
}
```
### Запустите лексер:

```bash
compiler lex --input examples/hello.src

# Вывод: 
# 1:1 KW_FN "fn"
# 1:4 IDENTIFIER "main"
# 1:8 LPAREN "("
# 1:9 RPAREN ")"
# 1:10 LBRACE "{"
# 2:5 KW_INT "int"
# 2:9 IDENTIFIER "counter"
# 2:16 ASSIGN "="
# 2:18 INT_LITERAL "42" 42
# 2:20 SEMICOLON ";"
# 3:1 RBRACE "}"
# 4:1 END_OF_FILE ""
```

### Или с выводом в файл:
```bash
compiler lex --input examples/hello.src --output tokens.txt
```

### Запуск тестов:
```bash
pytest
```