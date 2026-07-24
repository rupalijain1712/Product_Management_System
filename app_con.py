'''Product management system using python dictionary with GenAI

—-----------------------------------------------------------------------------------------------------------

Add product
View product
Search product
Update product
Delete product
AI insights


-------------------------------------------------------------------------------------------------------
'''
from groq import Groq
# Blank Dictionary object for product data
products={}

def load_dummy_data():
    '''
    LOAD THE SAMPLE DATA
    '''
    products[0] = {"name": "Laptop", "price": 40000}
    products[1] = {"name": "Smartphone", "price": 25000}
    products[2] = {"name": "Tablet", "price": 18000}
    products[3] = {"name": "Smart Watch", "price": 12000}
    products[4] = {"name": "Bluetooth Speaker", "price": 3500}
    products[5] = {"name": "Wireless Earbuds", "price": 4500}
    products[6] = {"name": "Gaming Mouse", "price": 1500}
    products[7] = {"name": "Mechanical Keyboard", "price": 3500}
    products[8] = {"name": "Monitor", "price": 14000}
    products[9] = {"name": "Printer", "price": 8500}
    products[10] = {"name": "External Hard Drive", "price": 6000}
    products[11] = {"name": "USB Flash Drive", "price": 800}
    products[12] = {"name": "Router", "price": 2800}
    products[13] = {"name": "Webcam", "price": 2200}
    products[14] = {"name": "Power Bank", "price": 1800}
    products[15] = {"name": "Digital Camera", "price": 32000}
    products[16] = {"name": "Projector", "price": 28000}
    products[17] = {"name": "Graphics Card", "price": 45000}
    products[18] = {"name": "CPU Processor", "price": 22000}
    products[19] = {"name": "SSD 1TB", "price": 7500}

def display():
    if len(products)==0:
        print("no products available")
    else:
        for pid in products:
            print(f"ID:{pid}, Name : {products[pid]['name']},Price : {[products[pid]['price']]}")

def add_products():
    '''
    ADD THE PRODUCTS
    '''
    pid=int(input("Enter id:"))
    name=input("Enter product name:")
    price=float(input("Enter product price:"))

    if pid in products:
        print("Product already exits")
    else:
        products[pid]={'name':name,"price":price}
        print("Product successfully added")


def search_products():
    pid=int(input("Enter id:"))
    if pid in products:
        print(f"Product is {products[pid]}")
    else:
        print("Product not found")


def update_products():
    pid = int(input("Enter Product ID: "))

    if pid in products:

        print("What do you want to update?")
        print("1. Product Name")
        print("2. Product Price")
        print("3. Both Name and Price")

        choice = int(input("Enter your choice: "))

        match choice:

            case 1:
                name = input("Enter new product name: ")
                products[pid]['name'] = name
                print("Product name updated successfully.")

            case 2:
                price = float(input("Enter new product price: "))
                products[pid]['price'] = price
                print("Product price updated successfully.")

            case 3:
                name = input("Enter new product name: ")
                price = float(input("Enter new product price: "))
                products[pid]['name'] = name
                products[pid]['price'] = price
                print("Product updated successfully.")

            case _:
                print("Invalid choice.")

    else:
        print("Product not found.")

def delete_products():
    pid = int(input("Enter Product ID: "))

    if pid in products:
        del products[pid]
        print("Product deleted successfully.")
    else:
        print("Product not found.")

def ai_agent():
    query = input("Ask me about products: ")

    client = Groq(
        api_key='Groq_API_KEY'
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                'role': 'system','content': 'You are a helpful product assistant.'
            },
            {
                'role': 'user','content': query
            }
        ]
    )

    print("AI response:")
    print(response.choices[0].message.content)

def dashboard():

    while True:

        print("\n========= PRODUCT MANAGEMENT =========")
        print("1. View Products")
        print("2. Search Product")
        print("3. Add Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. AI Insights")
        print("7. Exit")

        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                display()
            case 2:
                search_products()
            case 3:
                add_products()
            case 4:
                update_products()
            case 5:
                delete_products()
            case 6:
                ai_agent()
            case 7:
                print("Thank you!")
                break
            case _:
                print("Invalid choice")

def main():
    load_dummy_data()   # Load sample products
    dashboard()         # Start the Product Management System

main()
