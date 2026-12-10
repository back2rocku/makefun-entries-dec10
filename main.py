"""Real-life error emitter: HTTP codes for human malfunctions."""

# Monday motivation returns a teapot-grade status code.
ERROR = "Error 418: I'm a teapot, and so is your Monday motivation — reboot the human and try again."


def raise_error():
    try:
        log = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        log = open('output/entry.txt', 'w', encoding='utf-8')
    with log:
        log.write(ERROR)
    print(ERROR)


raise_error()
