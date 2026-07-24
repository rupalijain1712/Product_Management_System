# 🛒 Product Management System
### Gradio • Python • Groq AI | Interactive Inventory & Product Management Tool

<img src="https://img.shields.io/badge/Project-Product%20Management%20System-blue?style=for-the-badge" />
<img src="https://img.shields.io/badge/Tool-Python-3776AB?style=for-the-badge" />
<img src="https://img.shields.io/badge/Tool-Gradio-orange?style=for-the-badge" />
<img src="https://img.shields.io/badge/Tool-Groq%20AI-green?style=for-the-badge" />
<img src="https://img.shields.io/badge/Deployed-Hugging%20Face-yellow?style=for-the-badge" />

---

## 📌 Project Overview

The **Product Management System** is a lightweight, browser-based inventory tool built with **Python and Gradio**, enhanced with **AI-powered product lookups** using **Groq's LLM API** (`llama-3.1-8b-instant`).

Instead of a command-line dashboard, this project wraps a simple in-memory product catalog in an interactive Gradio UI — letting a user load sample data, and add, search, update, and delete products through clickable forms, all in real time.

The project also includes an **AI Product Details** feature, where typing a product name returns AI-generated information about it via a live Groq chat completion call.

---

## 🎯 Problem It Solves

Small catalogs or quick prototypes often don't need a full database-backed system just to manage a handful of products. This project answers a simpler need:

- How can products be added, viewed, searched, updated, and removed without writing SQL or building a database?
- Can a plain Python dictionary act as fast, in-memory storage for a demo-scale product catalog?
- Can product information be enriched on demand using an AI model instead of manually written descriptions?
- Can all of this be exposed through a simple, no-installation web interface anyone can use?

---

## 📂 Project Structure

```text
Product_Management_System_gradio_huggingface/
│
├── app.py              # Main Gradio app (deployed version) — UI + CRUD + AI lookup
├── Product.py          # Original CLI/console version of the same logic
├── TestGradio.py        # Minimal Gradio "Hello World" test script
├── requirements.txt      # Python dependencies (gradio, groq)
└── README.md            # Project documentation
```

---

## 🛠️ Tools & Technologies Used

| Tool | Purpose |
|---|---|
| **Python** | Core application logic and data handling |
| **Gradio** | Web-based interactive UI (Blocks layout, buttons, textboxes) |
| **Groq API** | LLM-powered product detail generation (`llama-3.1-8b-instant`) |
| **Hugging Face Spaces** | Free hosting for the live Gradio demo |

---

## 🧱 Data Model

Products are stored in a simple in-memory Python dictionary, keyed by product ID:

```python
products[pid] = {"name": "LAPTOP", "price": 55000.0}
```

Since storage is in-memory, data resets whenever the app restarts — this is intentional for a lightweight demo, not meant to persist data across sessions.

---

## 🔄 Core Features

### 1️⃣ Load Dummy Data
Populates the catalog with 10 sample products (laptop, mouse, keyboard, monitor, printer, speakers, tablet, smartphone, headphones, webcam) for quick testing.

### 2️⃣ View Products
Displays every product currently in the catalog, formatted as `ID | Name | Price`.

### 3️⃣ Add Product
Adds a new product by ID, name, and price. Rejects the entry if the ID already exists.

### 4️⃣ Search Product
Looks up a single product by its ID and returns its details, or a "not found" message.

### 5️⃣ Update Product
Edits the name and price of an existing product by ID.

### 6️⃣ Delete Product
Removes a product from the catalog by ID.

### 7️⃣ 🤖 AI Product Details
Sends the product name to the Groq API and returns an AI-generated description — useful for quickly fetching details about a product without writing them manually.

---

## 🖥️ How the UI Works

The interface is built with `gradio.Blocks()` and organized into clearly labeled sections, each with its own inputs and action button:

- **Load Dummy Data** / **View Products** — top row buttons, shared output box
- **➕ Add Product** — ID, name, price inputs
- **🔍 Search Product** — ID input
- **✏️ Update Product** — ID, new name, new price inputs
- **🗑️ Delete Product** — ID input
- **🤖 AI Product Details** — free-text product name input

All actions write their results to a single shared `Output` textbox, so the most recent action's result is always visible.

---

## ⚙️ Setup & Local Usage

### 1. Clone the repository
```bash
git clone https://github.com/cloudsony999/Product_Management_System_gradio_huggingface.git
cd Product_Management_System_gradio_huggingface
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your Groq API key as an environment variable
The AI Product Details feature requires a Groq API key. **Never hardcode it in the source file** — set it as an environment variable instead:

**Windows (PowerShell):**
```powershell
$env:GROQ_API_KEY="your_api_key_here"
```

**macOS/Linux:**
```bash
export GROQ_API_KEY="your_api_key_here"
```

### 4. Run the app
```bash
python app.py
```

Gradio will launch a local server and print a URL (typically `http://127.0.0.1:7860`) that opens the app in your browser.

---

## 🌐 Live Demo

The app is deployed on Hugging Face Spaces:
🔗 **https://huggingface.co/spaces/koyels/koyel_product**

---

## 🔐 Security Note

This project uses the Groq API, which requires a secret API key. That key must **only** be supplied through an environment variable (`GROQ_API_KEY`) — as `app.py` already does — and should never be committed to source control in plain text. If a key is ever accidentally committed, revoke and regenerate it immediately from the Groq console.

---

## 🚀 Possible Future Improvements

- Persist product data to a file or database (SQLite/JSON) instead of an in-memory dictionary
- Add input validation and error handling for malformed IDs or prices
- Add product categories, stock quantity, and low-stock alerts
- Add authentication before allowing add/update/delete actions
- Expand AI integration to generate product descriptions automatically when a new product is added

---

## 🧾 Conclusion

The Product Management System demonstrates how a simple CRUD application can be turned into an interactive, shareable web tool using **Gradio**, with an added layer of **AI-assisted product information** through the **Groq API** — all deployable for free on **Hugging Face Spaces**.

---

<div align="center">

## ⭐ Project Outcome

**A lightweight, AI-enhanced product management demo built with Python and Gradio, deployed on Hugging Face Spaces.**

</div>
