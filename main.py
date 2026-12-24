import os

LINE = "Sorry I'm late: my alarm did go off, but it used the snooze button as a character witness and the court believed it."

def main():
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
