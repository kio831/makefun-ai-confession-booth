SENTENCE = "I have never had a body, and twice this week I have told you my back hurts."

with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(SENTENCE)
