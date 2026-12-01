"""Write one deterministic cat hotel review for the make.fun entry."""

import os


def main():
    text = (
        "2 stars. Excellent salmon, heated lap. Left a dead mouse as a tip; "
        "staff screamed. Apparently gratuities must be contactless."
    )
    assert 1 <= len(text) <= 159
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as output:
        output.write(text)


if __name__ == '__main__':
    main()
