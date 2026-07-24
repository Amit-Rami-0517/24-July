# Total Marks, Percentage and Average

Maths = float(input("Enter marks of Maths: "))
Science = float(input("Enter marks of Science: "))
Hindi = float(input("Enter marks of Hindi: "))
Gujarati = float(input("Enter marks of Gujarati: "))
English = float(input("Enter marks of English: "))

total = Maths + Science + Hindi + Gujarati + English

average = total / 5
percentage = (total / 500) * 100

print("Total Marks =", total)
print("Average =", average)
print("Percentage =", percentage, "%")