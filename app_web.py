'''
product management system using python
dictionary with Gen AI (GROQ)

--------------------------------------------------
Deliverables/Expectations:

1. add product
2. view product
3. Search product
4. Update product
5. Delete product
6. AI Insights (GROQ API)

---------------------------------------

'''

from groq import Groq

#Blank Dictionary object for product storage
products={}


def load_dummy_data():        
    '''
    LOAD SAMPLE DATA
    '''
    products[1]={"name": "Laptop", "price": 40000}
    products[2]={"name": "Smartphone", "price": 22000}
    products[3]={"name": "Tablet", "price": 18000}
    products[4]={"name": "Smart TV", "price": 55000}
    products[5]={"name": "Bluetooth Speaker", "price": 3500}
    products[6]={"name": "Wireless Headphones", "price": 4500}
    products[7]={"name": "Gaming Mouse", "price": 1800}
    products[8]={"name": "Mechanical Keyboard", "price": 4200}
    products[9]={"name": "External Hard Disk", "price": 6200}
    products[10]={"name": "USB Pen Drive", "price": 850}
    products[11]={"name": "Webcam", "price": 2700}
    products[12]={"name": "WiFi Router", "price": 3200}
    products[13]={"name": "Printer", "price": 9800}
    products[14]={"name": "Monitor", "price": 14500}
    products[15]={"name": "Power Bank", "price": 1600}
    products[16]={"name": "Smart Watch", "price": 7800}
    products[17]={"name": "Digital Camera", "price": 38000}
    products[18]={"name": "Projector", "price": 29000}
    products[19]={"name": "Air Purifier", "price": 12500}
    products[20]={"name": "Microwave Oven", "price": 11000}
    return "Dummy Data Loaded!!!!"



def add_product(pid,name,price):
    '''
    ADD PRODUCT
    '''
    pid=int(pid)
    price=float(price)

    if pid in products:
        return "Product ID already exists!!!"
    else:
        products[pid]={"name":name,"price":price}
        return 'Product successfully added...'

def search_product(pid):
    '''
    Search Product
    '''
    pid=int(pid)

    if pid in products:
        p=products[pid]
        return f"Found -> Name: {p['name']}, Price: {p['price']}"
    else:
        return 'product not found...'

def update_product(pid,name,price):
    '''
    Update Product
    '''
    pid=int(pid)
    price=float(price)
    
    if pid in products:
        products[pid]["name"]=name
        products[pid]["price"]=price
        return 'Product Updated...'
    else:
        return 'product not found...'


def delete_product(pid):
    '''
    Delete Product
    '''
    pid=int(pid)
    if pid in products:
        del products[pid]
        return 'Product Deleted...'
    else:
        return 'product not found...'


def ai_product_details(query):
    '''
    GROQ API ENGAGEMENT
    '''
    
    client=Groq(
        api_key='Groq_API_KEY'
    )
    response=client.chat.completions.create(
        model='llama-3.1-8b-instant',
        messages=[
            {"role":"system","content":"You are a helpful product assistant"},
            {"role":"user","content":query}
        ]
        )
    return response.choices[0].message.content


def display_products():
    '''
    Display all products
    '''

    if not products:
        return "No products present..."

    output=""

    for pid in products:
        p=products[pid]
        output += f"ID: {pid} | Name: {p['name']} | Price: {p['price']}\n"

    return output