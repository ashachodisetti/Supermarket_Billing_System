from datetime import datetime

name = input("Enter your name:")
items_list = '''
Rice      Rs = 20/kg
Sugar     Rs = 30/kg
Salt      Rs = 20/kg
Oil       Rs = 80/ltr
Paneer    Rs = 110/kg
Maggi     Rs = 50/each
Colgate   Rs = 85/each
Lays      Rs = 10/each
'''


price = 0
pricelist = []
totalprice = 0


finalamount = 0
ilist = []
qlist = []
plist = []

items = {'rice': 20, 'sugar': 30, 'salt': 20, 'oil': 80, 'paneer': 110, 'maggi': 50, 'colgate': 85, 'lays': 10}



option = int(input('For the list of items, press 1: '))



if option == 1:
    print(items_list)



for i in range(len(items)):

    

    inp1 = int(input("If you want to buy, press 1 or press 2 to exit: "))

   

    if inp1 == 2:
        break

    if inp1 == 1:
        item = input("Enter your item: ")
        quantity = int(input('Enter quantity: '))

        

        if item.lower() in items.keys():
            price = quantity * items[item.lower()]
            pricelist.append((item, quantity, items[item.lower()], price))

            
            totalprice += price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)

            

        else:
            print("Sorry, the item is unavailable")

        

    else:
        print("You entered the wrong number")

    

gst = (totalprice * 5) / 100
finalamount = gst + totalprice



inp = input("Can I bill the items? Yes or No: ")



if inp.lower() == 'yes' and finalamount != 0:

    

    print(25 * '=', "Manu Supermarket", 25 * '=')
    print(28 * ' ', "Rajahmundry")
    print("Name:", name, 30 * " ", "Date:", datetime.now())
    print(75 * "-")
    print("S.No", 6 * " ", 'Items', 10 * " ", 'Quantity', 5 * " ", 'Price')

    

    for i in range(len(pricelist)):
        print((i + 1), 8 * ' ', ilist[i], 12 * ' ', qlist[i], 11 * " ", plist[i])

     

    print(75 * "-")
    print(50 * " ", 'Total Amount:', 'Rs', totalprice)
    print("GST Amount", 51 * " ", 'Rs', gst)
    print(75 * "-")
    print(50 * " ", 'Final Amount:', 'Rs', finalamount)
    print(75 * "-")
    print(25 * " ", 'Thanks for visiting')
    print(75 * "-")
