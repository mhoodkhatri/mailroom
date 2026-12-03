# issue.py: looking at the text of an issue.


def count_text(text: str, piece: str) -> int:
    # how many times piece appears in text, checked at every position
    count = 0
    i = 0
    while i < len(text):
        if text[i:i + len(piece)] == piece:
            count = count + 1
        i = i + 1
    return count
