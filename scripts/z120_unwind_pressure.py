"""UNWIND: WINDSEMI §19.6 pressure check at s=19/23, tangent at 1/14."""


def main():
    scale = 10**11
    # 2s = 38/23. Round the central value down before applying the
    # positive rational multipliers of the two tangent endpoints.
    num = 84**38 * scale**23
    left = right = 0
    for j in range(1, 2801):
        for k in range(2, 2801):
            b = (5*j + 1)*(2*k - 1) + 5
            c = (5*j + 1)*(2*k - 7) + 5
            m = 14*b + c
            assert -b <= c < b and m > 84
            target = num // m**38
            # A float only seeds the guess. Certify the floor by integer powers.
            lo = int(scale * (84/m)**(38/23))
            while lo**23 > target:
                lo -= 1
            while (lo+1)**23 <= target:
                lo += 1
            assert 0 <= lo and lo**23 <= target < (lo+1)**23
            left += lo*(23*m + 38*c)//(23*m)
            right += lo*(115*m - 342*c)//(115*m)
    print('scale, lower endpoints:', scale, left, right)
    assert min(left, right) > scale


if __name__ == '__main__':
    main()
