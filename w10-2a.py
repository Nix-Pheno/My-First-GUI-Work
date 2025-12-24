from tkinter import *
from time import strftime

root = Tk()
root.title("Roseanne Café")
root.option_add("*font", 'Hack 15')

label1 = Label(text='Roseanne Café', fg="white", bg="blue4")
label1.option_add('font', 'Hack 30')
label1.grid(row=0, columnspan=5)

# --- Variables ---
totalmenu = StringVar()
price = StringVar()

totalmenu.set('Start your order: ')
price.set('Your total price: 0 Baht')
allmenu = ''
orders = {}
totalprice = 0

# --- Order choosing function ---
def choose_menu(item_name, item_price):
    global totalprice, orders
    
    if item_name in orders:
        orders[item_name]["count"] += 1
    else:
        orders[item_name] = {"count": 1, "price": item_price}
    
    totalprice += item_price
    show_order()

def show_order():
    global totalprice, orders
    allmenu = "Your selected order:\n"
    for item, info in orders.items():
        count = info["count"]
        price_item = info["price"] * count
        allmenu += f"{item} x{count}  {price_item} Baht\n"
    totalmenu.set(allmenu)
    price.set(f"Your total price: {totalprice} Baht")


# --- Drink images ---
drinks = PhotoImage(file='drinksa.png')
matcha_pic = PhotoImage(file='Matchaa.png')
Thaitea_pic = PhotoImage(file='Thai teaa.png')
pinkMilk_pic = PhotoImage(file='pink milka.png')
Latte_pic = PhotoImage(file='Lattea.png')

# --- Ice cream images ---
Icecream = PhotoImage(file='icecreamsa.png')
vanilla_pic = PhotoImage(file='vanillaa.png')
cookiecream_pic = PhotoImage(file='cookiesa.png')
straw_pic = PhotoImage(file='strawberrya.png')
chocomint_pic = PhotoImage(file='Mint chocoa.png')

# --- Bakery images ---
bakery = PhotoImage(file='Bakerya.png')
waffle_pic = PhotoImage(file='wafflea.png')
croissant_pic = PhotoImage(file='croissanta.png')
baguette_pic = PhotoImage(file='baguettea.png')
pancake_pic = PhotoImage(file='pancakea.png')

def count():
    global count
    count += 1
    count.set(f'Total point : {count}')

# --- Sub-windows ---
def select_drinks():
    newroot = Toplevel(root)
    newroot.title("Drinks")

    Label(newroot, text='Drinks', fg='black').grid(row=0, columnspan=5)

    Button(newroot, text='Matcha\n70฿', image=matcha_pic, compound=TOP,
        command=lambda: choose_menu("Matcha", 70)).grid(row=2, column=0)

    Button(newroot, text='Thai tea\n40฿', image=Thaitea_pic, compound=TOP,
        command=lambda: choose_menu("Thai tea", 40)).grid(row=2, column=1)

    Button(newroot, text='Iced Pink Milk\n35฿', image=pinkMilk_pic, compound=TOP,
        command=lambda: choose_menu("Pink Milk", 35)).grid(row=3, column=0)

    Button(newroot, text='Coffee Latte\n60฿', image=Latte_pic, compound=TOP,
        command=lambda: choose_menu("Latte", 60)).grid(row=3, column=1)

def select_icecream():
    newroot = Toplevel(root)
    newroot.title("Ice Cream")

    Label(newroot, text='Ice Cream', fg='black').grid(row=0, columnspan=5)

    Button(newroot, text='Vanilla flavor\n50฿', image=vanilla_pic, compound=TOP,
        command=lambda: choose_menu("Vanilla", 50)).grid(row=2, column=0)

    Button(newroot, text='Strawberry flavor\n50฿', image=straw_pic, compound=TOP,
        command=lambda: choose_menu("Strawberry", 50)).grid(row=2, column=1)

    Button(newroot, text='Cookies and Cream\n50฿', image=cookiecream_pic, compound=TOP,
        command=lambda: choose_menu("Cookies & Cream", 50)).grid(row=3, column=0)

    Button(newroot, text='Chocolate Mint\n50฿', image=chocomint_pic, compound=TOP,
        command=lambda: choose_menu("Choco Mint", 50)).grid(row=3, column=1)

def select_bakery():
    newroot = Toplevel(root)
    newroot.title("Bakery")

    Label(newroot, text='Bakery', fg='black').grid(row=0, columnspan=5)

    Button(newroot, text='Waffle\n35฿', image=waffle_pic, compound=TOP,
        command=lambda: choose_menu("Waffle", 35)).grid(row=2, column=0)

    Button(newroot, text='Croissant\n40฿', image=croissant_pic, compound=TOP,
        command=lambda: choose_menu("Croissant", 40)).grid(row=2, column=1)

    Button(newroot, text='Baguette\n50฿', image=baguette_pic, compound=TOP,
        command=lambda: choose_menu("Baguette", 50)).grid(row=3, column=0)

    Button(newroot, text='Pancake\n60฿', image=pancake_pic, compound=TOP,
        command=lambda: choose_menu("Pancake", 60)).grid(row=3, column=1)

# --- Main category buttons ---
Button(text='Drinks\nClick here', image=drinks, compound=TOP,
    command=select_drinks).grid(row=2, column=0)

Button(text='Ice cream\nClick here', image=Icecream, compound=TOP,
    command=select_icecream).grid(row=2, column=1)

Button(text='Bakery\nClick here', image=bakery, compound=TOP,
    command=select_bakery).grid(row=2, column=2)

# --- Show total order + price ---
Label(root, textvariable=totalmenu, fg="black", justify=LEFT).grid(row=5, column=0, columnspan=3, sticky=W)
Label(root, textvariable=price, fg="red").grid(row=6, column=0, columnspan=3, sticky=W)

def finish():
    root.destroy()
    root2=Tk()
    root2.option_add("*font",'PSL-omyim 30')
    Label(root2,text=f'Total price : {totalprice} Baht',fg='blue3',width=34).pack()
    root2.mainloop()
 
Button(textvariable=totalprice,fg='blue4',width=34).grid(row=3,columnspan=5,sticky=NSEW)
btn_finish=Button(text='Finish',fg='blue',command=finish)
btn_finish.grid(row=4,column=0,columnspan=5)
 
root.mainloop()