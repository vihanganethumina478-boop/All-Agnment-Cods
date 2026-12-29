print("=======================================================")
print("         🛒 🧮 Shopping Discount Calculator                 ")
print("=======================================================")

amount = float(input("💵 Enter Your Amount:"))

if amount < 1000:
    rate = 0

elif amount >= 1000 and amount <5000:
    rate = 5

    
elif amount >= 5000 and amount <10000:
    rate = 10

elif amount >= 10000:
    rate = 15

discount = amount * rate/100

final_amount = amount - discount

print("🎉 Discount amount:", discount)
print("👉 Final Amount:", final_amount)

print("-----------------------------------------------")
print("               Thank You ❤️")
print("-----------------------------------------------")