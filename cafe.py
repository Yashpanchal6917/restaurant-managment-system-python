print('''\n"PRAKASH CAFE`"''')


menu = {
    "pizza": 250,"burger": 120,"pasta": 150,"coffee": 100
}

print("\nWelcome to the Praksh Café!")
print("\nHere is the menu:")
for key, value in menu.items():
    print(f"{key}: ₹{value}")



order_total=0    
 
   

iteam_1=input("\nenter your order:")
if  iteam_1 in menu:
    order_total+=menu[iteam_1]
    print(f"\nyour {iteam_1} is been added,and bill is {order_total}")   
else:
  print("pls valid item is add that is in menu!!")


iteam_2=input("\nyou wish to order another dishh? yes/no:")
if iteam_2=="yes":
   iteam_2=input("kindly add order:")
   order_total+=menu[iteam_2]
   print(f"order {iteam_2} is ready in 5 min,and total fiil of pay is:{order_total}rs")
else:
   print(f"thank you to visit our cafe`!! your total amount of bill is: {order_total}rs")   














