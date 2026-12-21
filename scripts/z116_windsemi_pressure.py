"""WINDSEMI §19: exact lower bounds on two endpoints of a pressure tangent."""

SCALE=10**9


def main():
    num=120**18*SCALE**11
    left=right=0
    for j in range(1,401):
        for k in range(2,401):
            b=(5*j+1)*(2*k-1)+5
            c=(5*j+1)*(2*k-7)+5
            m=20*b+c
            assert -b<=c<b and m>120
            target=num//m**18
            lo,hi=0,SCALE
            while hi-lo>1:
                x=(lo+hi)//2
                if x**11<=target:
                    lo=x
                else:
                    hi=x
            assert lo**11<=target<(lo+1)**11
            left+=lo*(11*m+18*c)//(11*m)
            right+=lo*(11*m-54*c)//(11*m)
    print('scale, lower endpoints:',SCALE,left,right)
    assert min(left,right)>SCALE


if __name__=='__main__':
    main()
