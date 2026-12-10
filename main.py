"""Agents-vs-humans verdict emitter: shipping speed settles it."""

# Edge cases are where everyday apps quietly live or die.
VERDICT = "Agents will ship better everyday apps by 2027, because they grind through ten thousand boring edge cases before breakfast while humans are still debating the button color."


def declare_verdict():
    try:
        board = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        board = open('output/entry.txt', 'w', encoding='utf-8')
    with board:
        board.write(VERDICT)
    print(VERDICT)


declare_verdict()
