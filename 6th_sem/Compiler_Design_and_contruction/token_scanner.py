# Program 2: Open a Text File, Scan Every Token and Display Them in a Table

import re
import sys
from pathlib import Path


KEYWORDS = {
    "int",
    "float",
    "char",
    "if",
    "else",
    "while",
    "for",
    "return",
    "void",
}

OPERATORS = {"+", "-", "*", "/", "=", "<", ">", "==", "!=", "<=", ">=", "++", "--"}
SEPARATORS = {"(", ")", "[", "]", "{", "}", ",", ";", ":"}

TOKEN_PATTERN = re.compile(
    r"""//[^\n]*|/\*[\s\S]*?\*/|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'"""
    r"|\d+|[A-Za-z_]\w*"
    r"|==|!=|<=|>=|\+\+|--|[+\-*/=<>]|[\(\)\[\]\{\},;:]|\s+|."
)


def read_source(file_path):
    return file_path.read_text(encoding="utf-8")


def token_type(lexeme):
    if lexeme.startswith(("'", '"')):
        return "String"
    if lexeme in KEYWORDS:
        return "Keyword"
    if lexeme.isdigit():
        return "Constant"
    if lexeme[0].isalpha() or lexeme[0] == "_":
        return "Identifier"
    if lexeme in OPERATORS:
        return "Operator"
    if lexeme in SEPARATORS:
        return "Separator"
    return "Symbol"


def scan(source):
    for lexeme in TOKEN_PATTERN.findall(source):
        if lexeme.isspace() or lexeme.startswith("//") or lexeme.startswith("/*"):
            continue
        yield lexeme, token_type(lexeme)


def main():
    default_file = Path(__file__).with_name("comment_check.py")
    source_file = Path(sys.argv[1]) if len(sys.argv) > 1 else default_file
    try:
        source = read_source(source_file)
    except FileNotFoundError:
        print(f"Error: File not found: {source_file}", file=sys.stderr)
        return 1

    print(f"{'Lexeme':<15}Token Type")
    print("-" * 30)
    for lexeme, kind in scan(source):
        print(f"{lexeme:<15}{kind}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
