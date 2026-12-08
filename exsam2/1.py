# 1) კილომეტრების გადაყვანა მეტრებშიამოცანა: მომხმარებელს შემოაყვანინეთ მანძილი კილომეტრებში და გადაიყვანეთ მეტრებში 

distance = float(input("მანძილი: "))
meters = distance * 1000 
print(meters)

# 2) სამი საგნის ქულის საშუალო ან შეჯამებაამოცანა: მომხმარებელს შემოაყვანინეთ 3 საგნის ქულა,
# შეინახეთ ცვლადებში, შექმენით ცვლადი total_score და დაპრინტეთ: "Total score: [ჯამი]".

score1 = float(input("ქულა: "))
score2 = float(input("ქულა: "))
score3 = float(input("ქულა: "))

total_score = score1 + score2 + score3

print(total_score)


# 3) ბალანსის შევსება
# ამოცანა: მომხმარებელს შემოაყვანინეთ ამჟამინდელი ბალანსი და დამატებითი თანხა,
# გამოთვალეთ ჯამური ბალანსი და დაპრინტეთ: "After adding [დამატებული] balance will be [ჯამი]"

balance = float(input("ამჟამინდელი თანხა: "))
added = float(input("დამატებითი თანხა: "))

total = balance + added

print(f"After adding {added} balace will be {total} ")


# 4) ასაკის შემოწმება (Boolean)
# ამოცანა: მომხმარებელს შემოაყვანინეთ ასაკი და შეამოწმეთ, არის თუ არა ის 18-ის ან მეტის (True/False).

age = float(input("ასაკი: "))
if age >= 18:
    print("true")
else:
    print("false")


# 5) მგზავრობის დროისა და ლიმიტის შემოწმება
# ამოცანა: მომხმარებელს შემოაყვანინეთ:
# სიჩქარე (კმ/სთ)
# გასავლელი მანძილი (კმ)
# მაქსიმალური დასაშვები დრო (სთ)
# გამოთვალეთ დრო (მანძილი / სიჩქარე) და დაბეჭდეთ ჩაეტევა თუ არა (True/False).


speed = float(input("სიჩქარე: "))
distance = float(input("მანძილი: "))
max_time = float(input("დასაშვები დრო: "))

time = distance / speed 

print(time < max_time)



# 6) დადებითი, უარყოფითი თუ ნული / 5-ზე ჯერადობა
# ამოცანა: მომხმარებელს შემოაყვანინეთ რიცხვი და შეამოწმეთ იყოფა თუ არა უნაშთოდ 5-ზე.
# თუ იყოფა, დაპრინტეთ "Divisible by 5", თუ არა — "Not divisible by 5".


num = float(input("შემოიყვანე რიცხვი: "))

if num % 5 == 0:
    print("Divisible by 5")
else:
    print("not divisible by 5")



# 7) მომხმარებელს შემოაყვანინეთ რიცხვი, თუ ეს რიცხვი უნაშთოდ იყოფა 3-ზე ან 5-ზე დაპრინტეთ: 
# "Special number!", სხვა შემთხვევაში: "Regular number!" დამიწერე ეს პასუხი

num = float(input("შემოიყვანეთ რიცცხვი: "))
if num % 3 == 0 or num % 5 == 0:
    print("special number!")
else:
    print("regulr number!")


# 8) ფასდაკლების შემოწმება (or)
# ამოცანა: მომხმარებელს შემოაყვანინეთ ასაკი და სტუდენტის სტატუსი ("yes" ან "no").
# თუ მომხმარებელი 18 წელზე ნაკლებისაა ან სტუდენტია ("yes"), დაპრინტეთ "Discount applied",
# სხვა შემთხვევაში — "Full price".


age = float(input("ასაკი: "))
student = input("ხარ თუ არა სტუდენტი yes or no: ")

if age < 18 or student == "yes":
    print("Discount applied")
else:
    print("full price")


# 9) გამოცდაზე დაშვება (and)
# ამოცანა: მომხმარებელს შემოაყვანინეთ დასწრების პროცენტი და საკონტროლოების ქულა.
# დაიშვება მხოლოდ მაშინ, თუ დასწრება 75-ის ან მეტისაა და ქულა 50-ის ან მეტისაა. 
# დაპრინტეთ "Allowed" ან "Not allowed".

attend = float(input("დასწრების პროცენტი: "))
score = float(input("საკონტროლოს ქულა: "))

if attend >= 75 and score >= 50:
    print("allowed")
else:
    print("not allowed")


# 10) დიაპაზონში მოხვედრა (and)ამოცანა: მომხმარებელს შემოაყვანინეთ რიცხვი. შეამოწმეთ,
# მდებარეობს თუ არა რიცხვი 10-სა და 20-ს შორის (ჩათვლით: $10 \le x \le 20$).
# თუ კი, დაპრინტეთ "In range", თუ არა — "Out of range".


num = float(input("შემოიყვანეთ რიცხვი: "))

if num > 10 and num < 20:
    print("in range")
else:
    print("out of range")

