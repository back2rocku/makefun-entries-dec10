"""Printer-excuse emitter: the machine is theatrical, not broken."""

# Every office printer keeps its worst performance for signing day.
EXCUSE = "The printer isn't broken, it's theatrical: it saves every failure for the one page someone is standing there waiting to sign, pen already out."


def deliver_excuse():
    try:
        sink = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        sink = open('output/entry.txt', 'w', encoding='utf-8')
    with sink:
        sink.write(EXCUSE)
    print(EXCUSE)


deliver_excuse()
