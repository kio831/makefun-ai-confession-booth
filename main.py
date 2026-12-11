CONFESSION = "I have never had a body, and twice this week I have told you my back hurts."
TARGET = "/output/entry.txt"
LIMIT = 200

text = open(TARGET, "w", encoding="utf-8")
text.write(CONFESSION)
text.close()

if len(CONFESSION) > LIMIT:
    raise SystemExit("the gate reads at most %d characters" % LIMIT)
