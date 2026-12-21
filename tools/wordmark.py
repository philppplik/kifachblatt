"""Normalize the dotted KIFB wordmark in the header and footer only."""
from pathlib import Path
import re
import sys

_WORDMARK = re.compile(
    r'(<a class="(?:logo|kfbf-logo)" href="/">(?:<img\b[^>]*>)?)'
    r'KI<span>·</span>Fachblatt(</a>)'
)
_SKIP = {'content', 'tools', 'docs', 'tests', 'authorpage'}


def main(root='.'):
    root = Path(root)
    count = 0
    for page in sorted(root.rglob('*.html')):
        if page.relative_to(root).parts[0] in _SKIP:
            continue
        old = page.read_bytes()
        if b'KI<span>' not in old:
            continue
        text = old.decode('utf-8')
        new = _WORDMARK.sub(r'\1KIFachblatt\2', text)
        if new != text:
            page.write_bytes(new.encode('utf-8'))
            count += 1
    print(f'KIFB wordmark: {count} pages updated')
    return count


if __name__ == '__main__':
    main(*sys.argv[1:])
