import gradio as gr
from groq import Groq
from app_web1 import *


with gr.Blocks() as ap:
    gr.Markdown('## Product Management System with Groq Gen AI')
    # output_box=gr.Textbox(label='output',lines=40)

    with gr.Row():
        load=gr.Button("LOAD DUMMY DATA")
        view=gr.Button("VIEW PRODUCTS")
    output_box=gr.Textbox(label='output',lines=40)

    load.click(load_dummy_data,outputs=output_box)
    
    view.click(display_products,outputs=output_box)

    #ADD PRODUCTS

    gr.Markdown("ADD PRODUCT")
    add_pid=gr.Textbox(label='PRODUCT ID')
    name=gr.Textbox(label='PRODUCT NAME')
    price=gr.Textbox(label='PRODUCT PRICE')
    addb=gr.Button("ADD PRODUCT")
    addb.click(add_product,inputs=[add_pid,name,price],outputs=output_box)

    #Search Products

    gr.Markdown("SEARCH PRODUCT")
    search_pid=gr.Textbox(label='PRODUCT ID')
    searchb=gr.Button("SEARCH PRODUCT")
    searchb.click(search_product,inputs=search_pid,outputs=output_box)

    #UPDATE PRODUCTS
    
    gr.Markdown("UPDATE PRODUCT")
    uid=gr.Textbox(label='PRODUCT ID')
    uname=gr.Textbox(label='PRODUCT NAME')
    uprice=gr.Textbox(label='PRODUCT PRICE')
    updateb=gr.Button("UPDATE PRODUCT")
    updateb.click(update_product,inputs=[uid,uname,uprice],outputs=output_box)

    #DELETE PRODUCTS
        
    gr.Markdown("DELETE PRODUCT")
    delete_pid=gr.Textbox(label='PRODUCT ID')
    deleteb=gr.Button("DELETE PRODUCT")
    deleteb.click(delete_product,inputs=delete_pid,outputs=output_box)


    #AI PRODUCTS
    gr.Markdown("AI PRODUCT")
    query=gr.Textbox(label="ASK AI")
    aib=gr.Button("ASK")
    aib.click(ai_product_details,inputs=query,outputs=output_box)






ap.launch()