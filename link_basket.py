"""Link Sorter · 链接整理"""

import argparse
import re
import sys
from urllib.parse import unquote, urlsplit, urlunsplit

URL_PATTERN = re.compile(r'https?://[^\s<>"`]+', re.IGNORECASE)


def markdown_label(value):
    return re.sub(r'([\\\[\]`*_])', r'\\\1', value)


def reading_list(source):
    groups = {}
    for match in URL_PATTERN.finditer(source):
        candidate = match.group().rstrip('.,;!?')
        while candidate.endswith(')') and candidate.count(')') > candidate.count('('):
            candidate = candidate[:-1]
        try:
            parts = urlsplit(candidate)
            host = parts.hostname
        except ValueError:
            continue
        if not host or parts.username is not None:
            continue
        url = urlunsplit(parts._replace(fragment=''))
        slug = unquote(parts.path.rstrip('/').rsplit('/', 1)[-1])
        label = ' '.join(re.sub(r'[-_]+', ' ', slug).split()) or host
        groups.setdefault(host, {}).setdefault(url, label)

    sections = ['# 链接整理 · 阅读清单']
    for host, links in sorted(groups.items()):
        entries = [f'- [ ] [{markdown_label(label)}](<{url}>)' for url, label in links.items()]
        sections.append(f'## {markdown_label(host)}\n\n' + '\n'.join(entries))
    return '\n\n'.join(sections) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', type=argparse.FileType('r', encoding='utf-8'), default=sys.stdin, metavar='笔记文件', help='省略时从标准输入读取 UTF-8 文本')
    args = parser.parse_args()
    with args.file as source:
        sys.stdout.write(reading_list(source.read()))


if __name__ == '__main__':
    main()
