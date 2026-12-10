"""Session-expired emitter: security theatre with a shredder."""

# Fifteen idle minutes, and the masterpiece becomes confetti.
NOTICE = "Session expired: I guarded your half-written masterpiece for 15 minutes, then shredded it for your security, obviously."


def announce_expiry():
    try:
        screen = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        screen = open('output/entry.txt', 'w', encoding='utf-8')
    with screen:
        screen.write(NOTICE)
    print(NOTICE)


announce_expiry()
