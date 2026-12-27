"""UNWIND: WINDSEMI §19.6 pressure check at s=14/17 (all integer)."""


def main():
    scale = 10**9
    # 2s = 28/17. Round the central value down before applying the
    # positive rational multipliers of the two tangent endpoints.
    num = 120**28 * scale**17
    left = right = 0
    for j in range(1, 1001):
        for k in range(2, 1001):
            b = (5*j + 1)*(2*k - 1) + 5
            c = (5*j + 1)*(2*k - 7) + 5
            m = 20*b + c
            assert -b <= c < b and m > 120
            target = num // m**28
            lo, hi = 0, scale
            while hi-lo > 1:
                x = (lo+hi)//2
                if x**17 <= target:
                    lo = x
                else:
                    hi = x
            assert lo**17 <= target < (lo+1)**17
            left += lo*(17*m + 28*c)//(17*m)
            right += lo*(17*m - 84*c)//(17*m)
    print('scale, lower endpoints:', scale, left, right)
    assert min(left, right) > scale


if __name__ == '__main__':
    main()
