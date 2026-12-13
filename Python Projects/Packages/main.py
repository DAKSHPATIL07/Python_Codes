num1=int(input("Enter a no 1: "))
num2=int(input("Enter a no 2: "))



from math_ops.Basic.add import add
from math_ops.Basic.sub import sub
from math_ops.Adavanced.mul import mul
from math_ops.Adavanced.div import div

print("addition: " , add(num1,num2) )
print("subtraction: " , sub(num1,num2) )
print("multiplication: " , mul(num1,num2) )
print("division: " , div(num1,num2) )

