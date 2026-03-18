import ast
import os
import re
from dataclasses import dataclass, field
from typing import Dict, List, Tuple


@dataclass
class FileReport:
    path: str
    words: int
    sentences: int
    reading_ease: float
    long_lines: int
    todos: int
    missing_title: bool
    python_errors: List[str] = field(default_factory=list)


def _count_syllables(word: str) -> int:
    word = word.lower().strip()
    vowels = "aeiouy"
    count = 0
    prev_was_vowel = False
    for char in word:
        is_vowel = char in vowels
        if is_vowel and not prev_was_vowel:
            count += 1
        prev_was_vowel = is_vowel
    if word.endswith("e") and count > 1:
        count -= 1
    return max(count, 1)


def _split_sentences(text: str) -> List[str]:
    parts = re.split(r"[.!?]+", text)
    return [p.strip() for p in parts if p.strip()]


def _extract_code_blocks(text: str) -> List[Tuple[str, str]]:
    pattern = re.compile(r"```(\w+)?\n(.*?)```", re.DOTALL)
    blocks = []
    for match in pattern.finditer(text):
        lang = (match.group(1) or "").strip().lower()
        code = match.group(2)
        blocks.append((lang, code))
    return blocks


def _check_python_blocks(blocks: List[Tuple[str, str]]) -> List[str]:
    errors = []
    for idx, (lang, code) in enumerate(blocks, start=1):
        if lang and lang != "python":
            continue
        try:
            ast.parse(code)
        except SyntaxError as exc:
            errors.append(f"Block {idx}: {exc.msg} (line {exc.lineno})")
    return errors


def analyze_file(path: str, display_path: str, max_line: int = 120) -> FileReport:
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()

    words = re.findall(r"\b\w+\b", text)
    sentences = _split_sentences(text)
    syllables = sum(_count_syllables(word) for word in words)

    words_count = len(words)
    sentence_count = max(len(sentences), 1)
    reading_ease = 206.835 - 1.015 * (words_count / sentence_count) - 84.6 * (
        syllables / max(words_count, 1)
    )

    long_lines = sum(1 for line in text.splitlines() if len(line) > max_line)
    todos = len(re.findall(r"\bTODO\b", text, flags=re.IGNORECASE))
    missing_title = not text.lstrip().startswith("# ")

    blocks = _extract_code_blocks(text)
    python_errors = _check_python_blocks(blocks)

    return FileReport(
        path=display_path,
        words=words_count,
        sentences=sentence_count,
        reading_ease=reading_ease,
        long_lines=long_lines,
        todos=todos,
        missing_title=missing_title,
        python_errors=python_errors,
    )


def collect_markdown_files(root: str) -> List[str]:
    files: List[str] = []
    for base, _, filenames in os.walk(root):
        for name in filenames:
            if name.lower().endswith(".md"):
                files.append(os.path.join(base, name))
    return sorted(files)


def audit_folder(root: str) -> List[FileReport]:
    reports = []
    root_abs = os.path.abspath(root)
    for path in collect_markdown_files(root_abs):
        relative = os.path.relpath(path, root_abs)
        reports.append(analyze_file(path, relative))
    return reports
