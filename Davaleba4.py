
weight = float(input("შეიყვანეთ წონა (კგ): "))
height = float(input("შეიყვანეთ სიმაღლე (მ), მაგ. 1.75: "))

bmi = weight / height ** 2
print("თქვენი BMI არის:", bmi)

if bmi < 19:
    print("underweight")
elif bmi <= 25:
    print("normalweight")
else:
    print("overweight")


num1 = float(input("შეიყვანეთ პირველი რიცხვი: "))
operator = input("შეიყვანეთ ოპერატორი: ")
num2 = float(input("შეიყვანეთ მეორე რიცხვი: "))

if operator == "+":
    print("შედეგი:", num1 + num2)
elif operator == "-":
    print("შედეგი:", num1 - num2)
elif operator == "*":
    print("შედეგი:", num1 * num2)
elif operator == "/":
    if num2 == 0:
        print("ნულზე გაყოფა არ შეიძლება")
    else:
        print("შედეგი:", num1 / num2)
else:
    print("არასწორი ოპერატორი")


a = float(input("შეიყვანეთ პირველი რიცხვი: "))
b = float(input("შეიყვანეთ მეორე რიცხვი: "))
c = float(input("შეიყვანეთ მესამე რიცხვი: "))

if a == b or a == c or b == c:
    print("გთხოვთ, შეიყვანოთ განსხვავებული რიცხვები")
elif a > b and a > c:
    print("ყველაზე დიდი რიცხვია:", a)
elif b > a and b > c:
    print("ყველაზე დიდი რიცხვია:", b)
else:
    print("ყველაზე დიდი რიცხვია:" , c)