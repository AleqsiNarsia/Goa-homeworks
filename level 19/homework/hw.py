# def არის Python-ის საკვანძო სიტყვა, რომლის დახმარებითაც ვქმნით ფუნქციას.
# ფუნქცია არის კოდის ნაწილი, რომელსაც შეგვიძლია მივანიჭოთ სახელი
# და საჭიროების შემთხვევაში რამდენჯერმე გამოვიყენოთ.
# ფუნქციის შესაქმნელად ვიყენებთ def-ს, შემდეგ ვწერთ ფუნქციის სახელს
# და ფრჩხილებს.
# ფუნქციის შესასრულებლად კი საჭიროა მისი გამოძახება (call).


def check_number():
    num = int(input("Enter a number: "))

    if num % 2 == 0:
        print("Number is even!")
    else:
        print("Number is odd!")

check_number()



def sum_of_digits():
    num = 58392
    total = 0

    while num > 0:
        digit = num % 10
        total += digit
        num //= 10
    print("Sum of digits:", total)
sum_of_digits()



def divisible_numbers():
    num = 1
    count = 0

    while num <= 200:
        if num % 3 == 0 and num % 5 == 0:
            count += 1
        num += 1
    print("Total numbers:", count)

divisible_numbers()



def even_digit_char():
    text = "Hello, my name is Ben and my last name is Dover"
    i = 0
    while i < len(text):
        if i % 2 == 0:
            print(text[i])
        i += 1

even_digit_char()