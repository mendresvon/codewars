from preloaded import NATO # NATO['A'] == 'Alfa', etc
​
def to_nato(words : str) -> str:
    return ' '.join(NATO.get(ch.upper(), ch) for ch in words.rstrip() if ch != ' ')