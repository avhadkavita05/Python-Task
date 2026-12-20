# Objective
# Develop a menu-driven Shopping Cart and Billing System using Python. The program should allow customers to view available products, add products to their cart, view cart details, remove products, and generate the final bill.

products = {
    101: {"name": "Laptop", "price": 45000},
    102: {"name": "Mouse", "price": 500},
    103: {"name": "Keyboard", "price": 1200},
    104: {"name": "Monitor", "price": 8000},
    105: {"name": "Headphones", "price": 1500}
}


# Task 1: Show Product List
# •	Display all available products with their product ID, name, and price.
# •	Use a for loop to display the product details

print("----Show Product List----")
def Product_List():
    print("\n Available product List")
    for product_id , details in products.items():
        print(f'{product_id} {details['name']} {details['price']}')
# Product_List()

# Task 2: Add Product to Cart
# •	Ask the customer to enter a product ID.
# •	If the product exists, ask for the quantity.
# •	Add the selected product and quantity to the cart.
# •	If the product is already present in the cart, increase its existing quantity.
# •	Display an appropriate message if the product ID is invalid.
cart={}
def add_to_cart():
    product_id=int(input("Enter product ID: "))

    if product_id in products:
        quantity=int(input("Enter quantity: "))

        if quantity > 0:

            if product_id in cart:
                cart[product_id]+=quantity
            else:
                cart[product_id]=quantity

            print("Product Added!")
        else:
            print("Invalid quantity")
    else:
        print("Invalid product_id")

# add_to_cart(cart)
# print(cart)

# Task 3: View Cart
# •	Display all products added to the cart.
# •	Show product ID, product name, price, quantity, and subtotal.
# •	Calculate the subtotal using the formula:
# Subtotal = Price × Quantity
# •	If the cart is empty, display an appropriate message.

def View_Cart():
    if len(cart)==0:
        print("Cart is empty")
    else:
        print("\n Shopping cart:")

        for product_id,quantity in cart.items():

            name=products[product_id]['name']
            price=products[product_id]['price']
            subtotal=price*quantity 

            print("Product Id=",product_id)
            print("Product name=",name)
            print("Price=",price)
            print("Quantity:", quantity)
            print("Subtotal=",subtotal)

# View_Cart()


# Task 4: Remove Product from Cart
# •	Ask the customer to enter the product ID they want to remove.
# •	If the product exists in the cart, remove it.
# •	If the product is not present in the cart, display an appropriate message.

def Remove_product_id():

    product_id=int(input("Enter the productID want to remove: "))

    if product_id in cart:
        cart.pop(product_id)
        print("Product removed")
    else:
        print("Product not found")

# Remove_product_id()

# Task 5: Generate Bill
# •	Display all products in the cart with their prices, quantities, and subtotals.
# •	Calculate and display the total amount.
# •	Apply a 10% discount if the total amount is greater than ₹10,000.
# •	If the total amount is ₹10,000 or less, do not apply any discount.
# •	Calculate and display the final payable amount using the formula:
# Final Amount = Total Amount − Discount
# •	If the cart is empty, display a message asking the customer to add products first.


def generate_bill():

    if len(cart)==0:
        print("Your Cart is empty. Add product first.")

    else:
        total=0
        print("\n**********FINAL BILL*********")

        for product_id , quantity in cart.items():

            name=products[product_id]['name']
            price=products[product_id]['price']
            subtotal=price*quantity

            total=total+subtotal
        print("Total Amount:",total)

        if total>10000:
            discount=total*10/100
        else:
            discount=0

        final_amt=total-discount

        print("Discount:",discount)
        print("Final Amount:",final_amt)
# generate_bill()


# Task 6: Exit
# •	Display a thank-you message.
# •	Terminate the program using the break statement


def Shopping_Cart_System():

    while True:

        print("\n*********** SOPPING CART SYSTEM ************")
        print("1. Show product List")
        print("2. Add product to cart")
        print("3. View Cart")
        print("4. Remove product from cart")
        print("5. Generate Bill")
        print("6. Exit")

        choice = int(input("Enter Your Choice: "))
    
        if choice==1:
            Product_List()
        elif choice==2:
            add_to_cart()
        elif choice==3:
            View_Cart()
        elif choice==4:
            Remove_product_id()
        elif choice==5:
            generate_bill()
        elif choice==6:
            print("Thank You for shopping")
            break
        else:
            print("Invalid Choice! Please try again")

Shopping_Cart_System()



'''  -------OUTPUT------

----Show Product List----

*********** SOPPING CART SYSTEM ************
1. Show product List
2. Add product to cart
3. View Cart
4. Remove product from cart
5. Generate Bill
6. Exit
Enter Your Choice: 1

 Available product List
101 Laptop 45000
102 Mouse 500
103 Keyboard 1200
104 Monitor 8000
105 Headphones 1500

*********** SOPPING CART SYSTEM ************
1. Show product List
2. Add product to cart
3. View Cart
4. Remove product from cart
5. Generate Bill
6. Exit
Enter Your Choice: 2
Enter product ID: 102
Enter quantity: 12
Product Added!

*********** SOPPING CART SYSTEM ************
1. Show product List
2. Add product to cart
3. View Cart
4. Remove product from cart
5. Generate Bill
6. Exit
Enter Your Choice: 3

 Shopping cart:
Product Id= 102
Product name= Mouse
Price= 500
Quantity: 12
Subtotal= 6000

*********** SOPPING CART SYSTEM ************
1. Show product List
2. Add product to cart
3. View Cart
4. Remove product from cart
5. Generate Bill
6. Exit
Enter Your Choice: 4
Enter the productID want to remove: 105
Product not found

*********** SOPPING CART SYSTEM ************
1. Show product List
2. Add product to cart
3. View Cart
4. Remove product from cart
5. Generate Bill
6. Exit
Enter Your Choice: 5

**********FINAL BILL*********
Total Amount: 6000
Discount: 0
Final Amount: 6000

*********** SOPPING CART SYSTEM ************
1. Show product List
2. Add product to cart
3. View Cart
4. Remove product from cart
5. Generate Bill
6. Exit
Enter Your Choice: 6
Thank You for shopping

'''