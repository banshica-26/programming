a = int(input('a:'))
b = int(input('b:'))

print(f'before swap\n a: {a}\t b:{b}')

# c=a  
# a=b
# b=c
# a=a+b
# b = a-b
# a=a-b
# a = a*b
# b = a//b
# a = a//b
# a=a^b
# b=a^b
# a=a^b
a,b = b,a
print(f'after swap \n a:{a}\t b:{b}')