# COMP 340 Final Project
# Shabaan Saleem

def decipher(babyExp):
    srcCode = ""

    # mapping from baby words → actual characters
    babyMap = [
        ("baaaaaaaaa", "9"),
        ("baaaaaaaa", "8"),
        ("baaaaaaa", "7"),
        ("baaaaaa", "6"),
        ("baaaaa", "5"),
        ("baaaa", "4"),
        ("baaa", "3"),
        ("baa", "2"),
        ("ba", "1"),
        ("b", "0"),
        ("milk", "*"),
        ("mama", "("),
        ("dada", ")"),
        ("pee", "+"),
        ("gah", "-"),
        ("heh", "/")
    ]

    i = 0

    while i < len(babyExp):

        # skip spaces
        if babyExp[i] == " ":
            i += 1
            continue

        matched = False

        # try to match each baby word
        for word, value in babyMap:
            if babyExp[i:i+len(word)] == word:
                srcCode += value
                i += len(word)
                matched = True
                break

        # if nothing matched, move forward (safe fallback)
        if not matched:
            i += 1

    return srcCode