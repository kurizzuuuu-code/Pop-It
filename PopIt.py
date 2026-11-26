from tkinter import *
from tkinter import messagebox, simpledialog
from abc import ABC, abstractmethod

root = Tk() #creating main window for my application using tkinter 
root.title("Pop It") #this is the title
root.config(background='#77B1D4') #the background color of the window
root.geometry("1262x670") #this is the width and height of the window

# this is the brands logo
icon = PhotoImage(file='pic/popiticon.png') #the file path of the the icon or logo of the application
root.iconphoto(True, icon) #if its True all the window that will pop up will have the same icon photo, and if False 1 window will have the icon photo

#this is the backgrounds window 
bg_image = PhotoImage(file='pic/bgp.png')#the file path of the the background of the application
canvas = Canvas(root, width=1000, height=667, bg="#FFB6C1") #this is the width and height 
canvas.grid(row=0, column=0) #the row and column of the background 
canvas.create_image(0, 0, anchor="nw", image=bg_image) #this positioned to the top left corner of the canvas

#this config the row and column behavior
root.rowconfigure(0, weight=0)
root.columnconfigure(0, weight=0)

#cart 
my_cart = Listbox(root)
my_cart.grid(row=0, column=1, padx=(125, 0)) #placement of the cart

#list of items
list_of_item = Listbox(root)
list_of_item.grid(row=0, column=1, padx=(0, 125)) #placement of the listbox

#this is an empty dic, prevents you from duplication 
image_popups = {}

#this is the ENCAPSULATION, a class that has a private variables and methods
class MyItems:
    def __init__(self):
        self.__price_list = { # this is a dictionary of the items names and the prices 
            "Lafufu": 800,
            "Zimomo": 900,
            "Skull Panda": 850,
            "Man chao": 750,
            "Hirono": 950,
            "Labubu v1": 1000,
            "Labubu v2": 1100,
            "Labubu v3": 1200,
            "Sonny Angel v1": 500,
            "Sonny Angel v2": 600
        }
        self.__total = 0 #this is a private instance variable, this initializes the variable to 0

    def get_price(self, item):
        return self.__price_list.get(item, 0) # this gets the price of item

    def add_total(self, item):
        self.__total += self.get_price(item) # this add the item price to the total

    def remove_from_total(self, item):
        self.__total -= self.get_price(item) #this deletes the item price from the total when you delete it from your cart

    def get_total(self):
        return self.__total #gets the total amount 

#item object
pop_item = MyItems()

# this is the ABSTRACTION, defining the structure without implementation
class PopIt(ABC):
    @abstractmethod
    def display(self):
        pass # this a Placeholder method to enforce implementation in subclass

    def add_to_cart(self):
        add = list_of_item.curselection() #this get from the list items 
        if add:
            item_text = list_of_item.get(add) #this get the item name and price from the listbox
            item_name = item_text.split(":")[0].strip() #this get the item name, start at index 0 and stops at the colon
            price = pop_item.get_price(item_name) #this get the item price
            my_cart.insert(END, f"\U0001F6D2 {item_name} - \u20B1{price}") #this insert in cart
            pop_item.add_total(item_name) #this updates the total 
            total_label.config(text=f"Total: \u20B1{pop_item.get_total()}") #this updates the label total

#this is the INHERITANCE, implements from the abstract display method
class Cart(PopIt):
    def display(self):
        self.add_to_cart() #this is the POLYMORPHISM, use the same command from the PopIt class

#this function deletes item from the cart 
def delete_cart():
    selected = my_cart.curselection() #this get the item 
    if selected:
        item_text = my_cart.get(selected) # this selects the item in the cart
        item_name = item_text.split(" - \u20B1")[0][2:] #this get the item name 
        pop_item.remove_from_total(item_name) #this deletes the item from the total
        my_cart.delete(selected) #this removes the item you selected to delete in the cart
        total_label.config(text=f"Total: \u20B1{pop_item.get_total()}") #this updates the label total

        if item_name in image_popups: #this closes the image of the item once you exits it 
            image_popups[item_name].destroy()
            del image_popups[item_name]

#this function Checkout the items 
def checkout():
    total_amount = pop_item.get_total() #this gets the total amount
    if total_amount == 0: #this will show if your cart is empty
        messagebox.showwarning("Empty Cart", "Your cart is empty. Add something before checkout.")
        return

    #this will show a confirmation payment
    result = messagebox.askyesno("Confirm Payment", f"Your total is: \u20B1{total_amount}\nDo you want to pay now?") 
    if result: #if yes, it will pop up another window to enter your payment
        payment = simpledialog.askinteger("Payment", f"Your total is \u20B1{total_amount}.\nEnter amount to pay:")
        if payment is None:
            return
        if payment < total_amount: #if your payment is less than the total amount
            messagebox.showerror("Payment Error", f"Insufficient payment. You need \u20B1{total_amount - payment} more.")
            return
        change = payment - total_amount #this will show if your payment is successful, it will show the payment and the change
        messagebox.showinfo("Payment Successful", f"Thank you for shopping with Pop It!\nTotal paid: \u20B1{payment}\nChange: \u20B1{change}")
        
        my_cart.delete(0, END) # this clears the cart
        pop_item._MyItems__total = 0 #this clears or resets the total 
        total_label.config(text="Total: \u20B10") #updates the total label 

        for popup in list(image_popups.values()):
            popup.destroy() #closes the popups 
        image_popups.clear() #clear the dictionary 
    else:#this will show once you cancel your payment 
        messagebox.showinfo("Payment Cancelled", "You have cancelled the payment.") 

#this function views the item 
def view_item():
    selected = list_of_item.curselection() #this get the item and views it 
    if not selected: #if you havent select an item, this will show 
        messagebox.showwarning("No Selection", "Please select an item to view.")
        return

    item_text = list_of_item.get(selected)
    item_name = item_text.split(":")[0].strip()

    try: #this will pop up a new window with the item
        popup = Toplevel(root)
        popup.title(f"View: {item_name}")
        popup.config(bg="white")
       
        #this is the file directory of the items picture, its placement and background color
        img = PhotoImage(file=f"img/{item_name}.png")
        img_label = Label(popup, image=img, bg="#ffffff")
        img_label.image = img
        img_label.pack(pady=(10, 5))
        
        #this label display the items name and price 
        Label(popup, text=item_text, font=("Arial", 12), bg="#ffffff").pack()

        #this function gets the price of the item and put it in the cart, update the total, and close the pop up window 
        def add_and_close(): 
            price = pop_item.get_price(item_name)
            my_cart.insert(END, f"\U0001F6D2 {item_name} - \u20B1{price}")
            pop_item.add_total(item_name)
            total_label.config(text=f"Total: \u20B1{pop_item.get_total()}")
            popup.destroy()
        
        #this is the buttons of the add to cart and Cancel 
        Button(popup, text="Add to Cart", command=add_and_close, bg="#b5e7a0").pack(pady=(10, 5))
        Button(popup, text="Cancel", command=popup.destroy, bg="#ff474c").pack(pady=(0, 10))

    except Exception as e: #if there is not image found this will show 
        messagebox.showerror("Image Not Found", f"No image found for {item_name}")


#list of items and prices added to the listbox
items = [
    "Zimomo: \u20B1900", "Skull Panda: \u20B1850", "Man chao: \u20B1750", "Hirono: \u20B1950", "Labubu v1: \u20B11000",
    "Labubu v2: \u20B11100", "Labubu v3: \u20B11200", "Sonny Angel v1: \u20B1500", "Sonny Angel v2: \u20B1600", "Lafufu: \u20B1800"
]

#this insert each item into the listbox 
for item in items:
    list_of_item.insert(END, item)

#___LABELS___
Introduction1 = Label(root, text="Welcome to Pop It!", fg="#5c2233", bg="#77B1D4", font=("Impact", 22))
Introduction1.grid(row=0, column=1, pady=(0, 520))
Introduction2 = Label(root, text="Dive into the world", fg="#2e111a", bg="#77B1D4", font=("Times New Roman", 12, "bold"))
Introduction2.grid(row=0, column=1, pady=(0, 450))
Introduction3 = Label(root, text="full of stylish collectibles!", fg="#2e111a", bg="#77B1D4", font=("Times New Roman", 12, "bold"))
Introduction3.grid(row=0, column=1, pady=(0, 400))

selection_label = Label(root, text="ADD TO CART NOW!", fg="#FFFFC5", bg="#77B1D4", font=("Impact", 16))
selection_label.grid(row=0, column=1, pady=(0, 250))

total_label = Label(root, text=f"Total: \u20B10", fg="#2e111a", bg="#77B1D4", font=("Segoe UI", 12))
total_label.grid(row=0, column=1, pady=(570, 0), padx=(150, 0))

list_label = Label(root, text="Items", fg="#2e111a", bg="#77B1D4", font=("Verdana", 10))
list_label.grid(row=0, column=1, pady=(0, 200), padx=(0, 215))

cart_label = Label(root, text="Cart", fg="#2e111a", bg="#77B1D4", font=("Verdana", 10))
cart_label.grid(row=0, column=1, pady=(0, 200), padx=(215, 0))
#___LABELS___

#cart object
cart = Cart()

#___BUTTONS___
myButton1 = Button(root, text=" Add ", command=lambda: cart.display(), bg="#FFFFC5")
myButton1.grid(row=0, column=1, pady=(250, 0), padx=(120, 0))

myButton2 = Button(root, text="Delete", command=delete_cart, bg="#ff474c")
myButton2.grid(row=0, column=1, pady=(250, 0), padx=(208, 0))

myButton3 = Button(root, text="\U0001F6D2 Checkout", command=checkout, bg="#b5e7a0", font=("Arial", 10), padx=6, pady=2)
myButton3.grid(row=0, column=1, pady=(620, 0), padx=(150, 0))

myButton4 = Button(root, text=" View ", command=view_item, bg="#add8e6")
myButton4.grid(row=0, column=1, pady=(250, 0), padx=(35, 0))
#___BUTTONS___

#___RUNS_APP___
root.mainloop()