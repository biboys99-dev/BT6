def match_strings(words):
    return len([w for w in words if len(w) >= 2 and w[0] == w[-1]])

print(match_strings(['abc', 'xyz', 'aba', '1221']))  # Output: 2
