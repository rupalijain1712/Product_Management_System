import gradio as gr

from app_web12 import *


# ---------------- GRADIO UI ----------------

with gr.Blocks(title="Product Management System") as app:

    gr.Markdown(
        "# 🛒 Product Management System with Groq GenAI"
    )


    output = gr.Textbox(
        label="Output",
        lines=15
    )

    # ---------------- VIEW PRODUCTS ----------------

    with gr.Tab("View Products"):

        load_btn = gr.Button(
            "Load Dummy Data"
        )

        view_btn = gr.Button(
            "View Products"
        )


        load_btn.click(
            load_dummy_data,
            outputs=output
        )


        view_btn.click(
            display_products,
            outputs=output
        )



    # ---------------- ADD PRODUCT ----------------

    with gr.Tab("Add Product"):

        pid = gr.Textbox(
            label="Product ID"
        )

        name = gr.Textbox(
            label="Product Name"
        )

        price = gr.Textbox(
            label="Product Price"
        )


        add_btn = gr.Button(
            "Add Product"
        )


        add_btn.click(

            add_products,

            inputs=[
                pid,
                name,
                price
            ],

            outputs=output
        )



    # ---------------- SEARCH PRODUCT ----------------

    with gr.Tab("Search Product"):


        search_id = gr.Textbox(
            label="Product ID"
        )


        search_btn = gr.Button(
            "Search Product"
        )


        search_btn.click(

            search_products,

            inputs=search_id,

            outputs=output

        )



    # ---------------- UPDATE PRODUCT ----------------

    with gr.Tab("Update Product"):


        update_id = gr.Textbox(
            label="Product ID"
        )


        update_choice = gr.Dropdown(

            choices=[
                "Name",
                "Price"
            ],

            label="Update Field"

        )


        update_value = gr.Textbox(

            label="New Value"

        )


        update_btn = gr.Button(

            "Update Product"

        )


        update_btn.click(

            update_products,

            inputs=[
                update_id,
                update_choice,
                update_value
            ],

            outputs=output

        )



    # ---------------- DELETE PRODUCT ----------------

    with gr.Tab("Delete Product"):


        delete_id = gr.Textbox(

            label="Product ID"

        )


        delete_btn = gr.Button(

            "Delete Product"

        )


        delete_btn.click(

            delete_products,

            inputs=delete_id,

            outputs=output

        )



    # ---------------- AI INSIGHTS ----------------

    with gr.Tab("AI Product Assistant"):


        query = gr.Textbox(

            label="Ask about products",

            placeholder=
            "Example: Give products under 5000"

        )


        ai_btn = gr.Button(

            "Ask AI"

        )


        ai_btn.click(

            ai_agent,

            inputs=query,

            outputs=output

        )



# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    load_dummy_data()

    app.launch()