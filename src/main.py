from datetime import date 
from utils import add, subtract, multiply, divide, power, remainder


print("Mahmudul Hasan Ovi")
print("Today's date is:", date.today())

print("Addition", add(5,3))
print("Subtraction", subtract(5,3))
print("Multiplication", multiply(5,3))
print("Division", divide(6,3))
print("Division by zero", divide(6,0))

print("Power", power(2,3))
print("Remainder", remainder(10,3))