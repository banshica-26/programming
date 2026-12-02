
# wap to check entered number is even or odd!

n=int(input(f'Enter a number: '))
# if n % 2 ==0:
# if(n//2)*2==n:
# if n & 1 == 0:
# if n | 1 == n:
if(n>>1)<<1 == n:
    print(f'{n} is even number')
else:
    print(f'{n} is odd number')