"""Dev-horror emitter for make.fun: tells the migration nightmare."""

# One sentence, one production database, zero surviving rows.
ENTRY_TEXT = "He ran the migration on production at 3 a.m., watched every row vanish, and then remembered the backup job had been 'temporarily paused' since March — by him, at 2:59 a.m."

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
