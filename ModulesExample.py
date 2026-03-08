from math import *
import math


for i in range(1,11):
    print(i,pow(i,2),pow(i,3),round(sqrt(i),2),round(cbrt(i),2),sep="   ")

print(
math.exp(1),
math.exp(10),
math.exp(100),
sep="\n"
)

for i in range(1,100):
    print(math.exp(i))
print(math.log10(30))
print(math.log10(100))
print(math.log10(3785))
print(math.log10(785451))
print(math.remainder(27,7))
print(math.remainder(22,7))
print(math.fmod(27,7))
print(math.isqrt(22))
print(math.sqrt(22))
print(math.dist((25,7),(30,3)))
print(math.sqrt(4*4+5*5))

print(math.copysign(10,-25))
print(math.copysign(-10,25))
help(math.copysign)



print(math.copysign(12,-32))
print(math.sqrt(4*44**5))

