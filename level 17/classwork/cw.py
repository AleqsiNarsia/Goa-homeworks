number= int(input("რამდენი რიცხვი? "))
total = 0
count = 0

while count < number:
    number = int(input("შეიყვანეთ რიცხვი: "))
    total += number
    count += 1

print("Average:", total / number)



number = int(input("შეიყვანეთ რიცხვი: "))
total = 0

while total <= number:
    text = input("შეიყვანეთ სტრინგი: ")
    total += len(text)

print(total)



a = int(input("შემოიყვანეთ რიცხვი: "))
b = input("შემოიყვანე სიტყვა: ")

if a >= 0 and a <= len(b):
    print(b[a - 1])
else:
    print("არასწორი რიცხვი")












