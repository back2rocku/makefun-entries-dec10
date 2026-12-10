"""One-sentence horror: the 3 a.m. migration with no way back."""

# The scariest sentence in production is a backup that never ran.
STORY = "He ran the migration on production at 3 a.m., watched every row vanish, and then remembered the backup job had been 'temporarily paused' since March — by him, at 2:59 a.m., to save disk space."


def emit_story():
    try:
        out = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        out = open('output/entry.txt', 'w', encoding='utf-8')
    with out:
        out.write(STORY)
    print(STORY)


emit_story()
