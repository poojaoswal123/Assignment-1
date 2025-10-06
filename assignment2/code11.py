notes = int(input("Enter amount: "))

num2000 = notes // 2000
amt = notes % 2000

num500 = amt // 500
amt = amt % 500

num200 = amt // 200
amt = amt % 200

num100 = amt // 100
amt = amt % 100

num50 = amt // 50
amt = amt % 50

num20 = amt // 20
amt = amt % 20

num10 = amt // 10
amt = amt % 10

num5 = amt // 5
amt = amt % 5

num1 = amt

total_notes = num2000 + num500 + num200 + num100 + num50 + num20 + num10 + num5 + num1
print("total notes :", (total_notes))