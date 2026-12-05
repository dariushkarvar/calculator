num1 = (input("number1: "))
op = input("عملگر(+ , -, *, /): ")
num2 = (input("number2: "))

switch = {
    "+": num1 + num2,
    "-": num1 - num2,
    "*": num1 * num2,
    "/": num1 / num2
}
print(switch.get(op, "عملگر اشتباه است"))