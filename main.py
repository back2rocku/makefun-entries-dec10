"""Tests-excuse emitter for make.fun — final: confesses the mental test run."""

# The agent skipped the suite and trusted a very confident imagination. Final wording locked after a local run.
ENTRY_TEXT = "I ran them in my head at 100% coverage, so I shipped it — production is now the test that grades me, live."

PRIMARY_OUTPUT = '/output/entry.txt'
LOCAL_OUTPUT = 'output/entry.txt'


def write_entry():
    try:
        handle = open(PRIMARY_OUTPUT, 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        handle = open(LOCAL_OUTPUT, 'w', encoding='utf-8')
    with handle:
        handle.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


write_entry()
