cart = {}

items_list={
    "rice":10,
    "salt":20,
    "oil":150,
    "shampoo":40,
    "mysore soap":70,
    "boost":120,
    "mirchi powder":60,
    "sugar":65,
    "dhaal":20,
    "surf":55,
    "badam nuts":200,
}

name = input("Enter your name:").lower()
print(f"welcome to our super market {name}")

print("items   prices")
print("--"*25)
for items,prices in items_list.items():
  print(f"{items:15}{prices}")

while True:
  item_name= input("Enter your item name:") 

  if item_name =="exit":
    break
  if item_name in items_list:
   print("you added item successfully") 
   item_quantity= int(input("Enter your quantity:"))
   unit_price = items_list[item_name]
   total_price = unit_price*item_quantity
   cart[item_name]={"quantity": item_quantity,"total":total_price}
   #print(f"total price for your quantity ={total_price}")
  else:
    print("please enter valid input")

print("--"*25)
print(" FINAL BILL ")
print("--"*25)
print("items  prices")
print("--"*25)

grand_total=0

for item,details in cart.items():
  unit_price = items_list[item]
  print(f"{item:15}Qty:{details['quantity']}X Rs.{unit_price}=Rs.{details['total']}")
  grand_total += details['total']

tax_amount = grand_total*0.12
final_amount=grand_total+tax_amount

print(f"--"*25)
print(f"Subtotal:Rs.{grand_total}")
print(f"Tax(12%):Rs.{tax_amount}")
print(f"GRAND TOTAL:Rs.{final_amount}")
print(f"Thank you {name}for purchasing in our super market")