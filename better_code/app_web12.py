'''
Product Management System using Python Dictionary with GenAI

Features:
- Add Product
- View Product
- Search Product
- Update Product
- Delete Product
- AI Insights
'''
import os
from groq import Groq

# Product dictionary
products = {}
       

# ---------------- LOAD DATA ----------------

def load_dummy_data():

    products.clear()

    products.update({

        0: {"name": "Laptop", "price": 40000},
        1: {"name": "Smartphone", "price": 25000},
        2: {"name": "Tablet", "price": 18000},
        3: {"name": "Smart Watch", "price": 12000},
        4: {"name": "Bluetooth Speaker", "price": 3500},
        5: {"name": "Wireless Earbuds", "price": 4500},
        6: {"name": "Gaming Mouse", "price": 1500},
        7: {"name": "Mechanical Keyboard", "price": 3500},
        8: {"name": "Monitor", "price": 14000},
        9: {"name": "Printer", "price": 8500},
        10: {"name": "External Hard Drive", "price": 6000},
        11: {"name": "USB Flash Drive", "price": 800},
        12: {"name": "Router", "price": 2800},
        13: {"name": "Webcam", "price": 2200},
        14: {"name": "Power Bank", "price": 1800},
        15: {"name": "Digital Camera", "price": 32000},
        16: {"name": "Projector", "price": 28000},
        17: {"name": "Graphics Card", "price": 45000},
        18: {"name": "CPU Processor", "price": 22000},
        19: {"name": "SSD 1TB", "price": 7500}

    })

    return "Dummy products loaded successfully"



# ---------------- VIEW PRODUCTS ----------------

def display_products():

    if len(products) == 0:
        return "No products available"


    result = ""

    for pid, product in products.items():

        result += (
            f"ID : {pid}\n"
            f"Name : {product['name']}\n"
            f"Price : ₹{product['price']}\n"
            "-----------------------\n"
        )

    return result



# ---------------- ADD PRODUCT ----------------

def add_products(pid, name, price):

    try:

        pid = int(pid)
        price = float(price)


        if pid in products:
            return "Product already exists"


        products[pid] = {

            "name": name,
            "price": price

        }


        return "Product added successfully"


    except:

        return "Invalid input"



# ---------------- SEARCH PRODUCT ----------------

def search_products(pid):

    try:

        pid = int(pid)


        if pid in products:

            return (
                f"ID : {pid}\n"
                f"Name : {products[pid]['name']}\n"
                f"Price : ₹{products[pid]['price']}"
            )


        return "Product not found"


    except:

        return "Invalid Product ID"



# ---------------- UPDATE PRODUCT ----------------

def update_products(pid, choice, value):

    try:

        pid = int(pid)


        if pid not in products:

            return "Product not found"


        match choice:


            case "Name":

                products[pid]["name"] = value


            case "Price":

                products[pid]["price"] = float(value)


            case _:

                return "Invalid update option"



        return "Product updated successfully"



    except:

        return "Invalid input"



# ---------------- DELETE PRODUCT ----------------

def delete_products(pid):

    try:

        pid = int(pid)


        if pid in products:

            del products[pid]

            return "Product deleted successfully"


        return "Product not found"


    except:

        return "Invalid Product ID"



# ---------------- AI ASSISTANT ----------------

def ai_agent(query):


    client = Groq(

        api_key=os.getenv("GROQ_API_KEY")

    )


    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[

            {

                "role":"system",

                "content":
                "You are a helpful product management assistant."

            },

            {

                "role":"user",

                "content":
                f"""
Product Data:

{products}


Question:

{query}
"""

            }

        ]

    )


    return response.choices[0].message.content



# ---------------- CONSOLE TEST ----------------

def dashboard():

    while True:

        print("\nPRODUCT MANAGEMENT SYSTEM")

        print("1.View")
        print("2.Exit")


        choice=int(input("Enter choice: "))


        match choice:

            case 1:

                print(display_products())


            case 2:

                break



def main():

    load_dummy_data()

    dashboard()

# main()