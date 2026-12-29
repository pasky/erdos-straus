"""Finite gate in notes/z129/FLAT.md §1. Positive labels; no graph search."""


def arms(m):
    # Generate straight paths from 1 via the penultimate label x.
    for x in range(2, m, 2):
        a, b = m, x
        path = [a, b]
        while b > 1 and len(path) <= 10:
            digit = (a + b - 1) // b
            if digit % 2:
                break
            a, b = b, digit * b - a
            path.append(b)
        if b == 1:
            yield path[::-1]


def verify(word, residue, mixed):
    assert word[0:2] == [1, 2] and word[-1] == 1
    assert all(0 < x <= 1295 and (x + i) % 2 for i, x in enumerate(word))
    # The first switch can be either S or M. Force the other listed M's.
    p0 = next(x for x in range(1, 3360 * 37, 3360) if x % 37 == residue)
    for i in range(1, len(word) - 1):
        a, b, c = word[i - 1 : i + 2]
        if i not in mixed:
            assert (a + c) % (2 * b) == 0
        if i in mixed or i == 1:
            modulus = b if b % 2 else 2 * b
            assert (p0 + a * c) % modulus == 0 and 3360 * 37 % modulus == 0


def main():
    squares = {i * i % 37 for i in range(1, 37)}
    for length, goal in [(8, squares - {1}), (12, set(range(1, 37)) - squares)]:
        hits = {}
        for t in (1, 3, 5, 7, 15, 21, 35, 105):
            m = 37 * t
            if m > 1295:
                continue
            paths = list(arms(m))
            for left in paths:
                if left[1] != 2:
                    continue
                for right in paths:
                    if len(left) + len(right) != length + 2:
                        continue
                    product = left[-2] * right[-2]
                    z = -product % 37
                    if (product + 1) % t or z not in goal or z in hits:
                        continue
                    word = left + right[-2::-1]
                    verify(word, z, {len(left) - 1})
                    hits[z] = word
        print(length, sorted(hits))
        assert set(hits) == (goal - {12} if length == 8 else goal)
    verify([1, 2, 3, 28, 37, 26, 15, 4, 1], 12, {3, 4})
    print('12: extra path OK')


if __name__ == '__main__':
    main()
