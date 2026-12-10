"""Future-self letter emitter: one crypto lesson, sealed with hindsight."""

# The tuition was expensive; the notes are finally being taken.
LETTER = "Dear future me, Remember the night you bought the top because a stranger's chart had arrows: the lesson was never 'crypto is a scam,' it was that urgency is a salesperson. Next time, write the reason down, wait a day, and only buy what you'd still defend after a full night's sleep. Love, past you — poorer, but finally taking notes before buying."


def post_letter():
    try:
        mailbox = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        mailbox = open('output/entry.txt', 'w', encoding='utf-8')
    with mailbox:
        mailbox.write(LETTER)
    print(LETTER)


post_letter()
