#!/usr/bin/env python3
"""지침 원본과 프로젝트에 들어온 지침을 줄 단위로 비교한다.

  check_instructions.py               이 스레드가 시작할 때 받은 지침을 기록 파일에서 찾아 비교
  check_instructions.py --text FILE   FILE에 옮겨 적은 지침과 비교

파일을 고치지 않고 네트워크를 쓰지 않는다.
끝난 상태: 0 같음, 1 다름, 2 찾지 못하거나 읽지 못함
"""
import argparse
import difflib
import glob
import html
import json
import os
import re
import sys

ORIGINAL = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "references", "project-instructions.md")
AROUND = 3  # 앞뒤로 보여 줄 줄 수


def to_lines(text):
    """줄 끝 공백과 맨 앞뒤 빈 줄은 뜻이 없으므로 비교에서 뺀다."""
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").split("\n")]
    while lines and not lines[0]:
        lines.pop(0)
    while lines and not lines[-1]:
        lines.pop()
    return lines


def read(path):
    with open(path, encoding="utf-8-sig") as source:
        return to_lines(source.read())


def strings_in(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings_in(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings_in(item)


def session_start_text():
    """스레드가 시작할 때 받은 묶음(session-context)만 꺼낸다.

    기록 전체에서 찾으면 Claude가 원본 파일을 읽은 자리가 걸려,
    지침이 들어오지 않았는데도 '같음'이 나온다. 묶음 안의 메모리도
    지침이 아니므로 뺀다.
    """
    session = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    config = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    if not session:
        return None
    for path in glob.glob(os.path.join(glob.escape(config), "projects", "*",
                                       glob.escape(session) + ".jsonl")):
        with open(path, encoding="utf-8", errors="replace") as record:
            for row in record:
                if "<session-context" not in row:
                    continue
                try:
                    entry = json.loads(row)
                except ValueError:
                    continue
                for text in strings_in(entry):
                    block = re.match(r'\s*<session-context nonce="([^"]+)">', text)
                    if block:
                        end = text.find('</session-context nonce="%s">' % block.group(1))
                        inside = text[block.end():end if end >= 0 else None]
                        return re.sub(r'<project-memory nonce="([^"]+)".*?</project-memory nonce="\1">',
                                      "", inside, flags=re.S)
    return None


def instructions_in(text, original):
    """묶음 안의 제목 줄부터 지침 부분을 잘라 (앞 글, 지침, 뒤 글)로 돌려준다.

    묶음에 담길 때 들여쓰기나 &amp; 같은 표기가 더해질 수 있어 둘 다 풀어 보고,
    원본과 더 가까운 쪽을 쓴다. 지침이 끝나는 자리는 표시가 없으므로 원본에 있는
    마지막 줄까지로 보고, 그 앞뒤 글은 따로 보여 주어 덧붙은 글을 놓치지 않게 한다.
    """
    best, best_score = None, -1.0
    known = {line for line in original if line}
    for candidate in (text, html.unescape(text)):
        lines = to_lines(candidate)
        for start, line in enumerate(lines):
            if line.strip() != original[0]:
                continue
            indent = line[:len(line) - len(line.lstrip())]
            body = [row[len(indent):] if row.startswith(indent) else row
                    for row in lines[start:]]
            if body[:len(original)] == original:
                end, score = len(original), 2.0
            else:
                end = max(i for i, row in enumerate(body) if row in known) + 1
                score = difflib.SequenceMatcher(None, original, body[:end],
                                                autojunk=False).ratio()
            if score > best_score:
                before = [row for row in lines[:start] if row][-AROUND:]
                after = [row for row in body[end:] if row][:AROUND]
                best, best_score = (before, body[:end], after), score
    return best


def show_around(title, rows):
    print("%s:" % title)
    for row in rows or ["(없음)"]:
        print("  | " + row[:200])


def main():
    parser = argparse.ArgumentParser(description="지침 원본과 비교")
    parser.add_argument("--text", metavar="FILE", help="비교할 글이 든 파일")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    around = None
    try:
        original = read(ORIGINAL)
        if args.text is not None:
            found = read(args.text)
    except (OSError, UnicodeError) as error:
        print("읽지 못함: 비교하지 않았습니다. %s" % error)
        return 2

    if args.text is None:
        text = session_start_text()
        if text is None:
            print("찾지 못함: 이 대화가 시작할 때 받은 글을 기록 파일에서 찾지 못했습니다.")
            return 2
        parts = instructions_in(text, original)
        if parts is None:
            print("찾지 못함: 시작할 때 받은 글에 지침 제목 줄이 없습니다.")
            return 2
        before, found, after = parts
        around = before, after

    same = found == original
    if same:
        print("같음: 원본 %d줄, %d자가 빠짐없이 그대로 있습니다."
              % (len(original), len("\n".join(original))))
    else:
        print("다름: '-'는 원본에만 있는 줄, '+'는 들어온 글에만 있는 줄입니다.")
        for row in difflib.unified_diff(original, found, "원본", "들어온 글", lineterm="", n=0):
            print(row)
    if around:
        print("아래 앞뒤 글은 비교에 넣지 않았습니다. 지침에 덧붙인 규칙이 있는지 보세요.")
        show_around("지침 바로 앞", around[0])
        show_around("지침 바로 뒤", around[1])
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
