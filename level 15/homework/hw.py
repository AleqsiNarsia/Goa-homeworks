# 1. while loop მუშაობს იქამდე, სანამ მისი პირობა True არის.
# ყოველი ციკლის შესრულების შემდეგ პირობა თავიდან მოწმდება.
# როდესაც პირობა False გახდება, ციკლი გაჩერდება.


# 2.
name = input("შეიყვანე შენი სახელი: ")
number = int(input("შეიყვანე რიცხვი: "))

count = 0
while count < number:
    print(name)
    count += 1


# 3.
number = int(input("შეიყვანეთ დადებითი რიცხვი: "))

while number <= 0:
    number = int(input("შეიყვანეთ დადებითი რიცხვი: "))

count = 1
while count <= number:
    print(count)
    count += 1


# 4.
number = int(input("შეიყვანე რიცხვი: "))

count = 1
while count <= 10:
    print(number, "x", count, "=", number * count)
    count += 1


# 5.
tickets = 50

while tickets > 0:
    print("დარჩენილი ბილეთები:", tickets)
    buy = int(input("იყიდე ტიკეტი (1-5): "))

    if buy >= 1 and buy <= 5 and buy <= tickets:
        tickets -= buy
        print("You bought", buy, "tickets")
    else:
        print("არასწორი თანხა!")

print("ყველა ტიკეტი გაყიდულია!")


