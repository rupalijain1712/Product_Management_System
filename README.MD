# 🛒 Product Management System
### Python • Gradio • Groq Gen AI | Console & Web-Based Product Management Tool

<img src="https://img.shields.io/badge/Project-Product%20Management%20System-blue?style=for-the-badge" />
<img src="https://img.shields.io/badge/Tool-Python-3776AB?style=for-the-badge" />
<img src="https://img.shields.io/badge/Tool-Gradio-orange?style=for-the-badge" />
<img src="https://img.shields.io/badge/Tool-Groq%20Gen%20AI-green?style=for-the-badge" />
<img src="https://img.shields.io/badge/License-MIT-lightgrey?style=for-the-badge" />

---

## 📌 Project Overview

The **Product Management System** is a Python project that manages a product catalog using a simple in-memory dictionary, offered in **two interfaces**:

- A **console-based dashboard** (`app_con.py`) for menu-driven, terminal-only use
- A **Gradio web UI** (`gui.py` + `app_web.py`) for interactive, browser-based use

Both versions support the same core operations — add, view, search, update, and delete products — and both integrate **Groq's Generative AI API** to answer natural-language questions about products, going beyond simple lookups into AI-generated product insights.

---

## 🎯 Problem It Solves

Managing a small product catalog shouldn't require setting up a database. This project explores:

- How a plain Python dictionary can serve as fast, in-memory storage for CRUD operations
- How the same core logic can be exposed through two very different interfaces — command line vs. web UI
- How an LLM (via Groq) can be layered on top of a basic system to answer open-ended product questions, not just fixed lookups
- How a console prototype evolves into a shareable, clickable web tool

---

## 📂 Project Structure

```text
Product_Management_System/
│
├── app_con.py            # Console/CLI version — menu-driven dashboard
├── app_web.py            # Web-ready function library (used by the Gradio UI)
├── gui.py                # Gradio Blocks UI, wires app_web.py functions to buttons
├── requirements.txt       # Python dependencies
├── LICENSE                # MIT License
└── README.md              # Project documentation
```

---

## 🛠️ Tools & Technologies Used

| Tool | Purpose |
|---|---|
| **Python** | Core application logic and dictionary-based data storage |
| **Gradio** | Web-based interactive UI (Blocks layout, buttons, textboxes) |
| **Groq API** | LLM-powered AI Insights / AI Product Details (`llama-3.3-70b-versatile` in the console version, `llama-3.1-8b-instant` in the web version) |

---

## 🧱 Data Model

Products are stored in a simple in-memory Python dictionary, keyed by product ID:

```python
products[pid] = {"name": "Laptop", "price": 40000}
```

Data is loaded fresh each run via `load_dummy_data()` and is not persisted between sessions — this is a learning/demo project, not built for long-term storage.

---

## 🔄 Core Features

### 1️⃣ Load Dummy Data
Populates the catalog with a starter set of sample electronics products (laptop, smartphone, tablet, smart watch, speakers, earbuds, keyboard, monitor, and more).

### 2️⃣ View / Display Products
Lists every product currently in the catalog as `ID | Name | Price`.

### 3️⃣ Add Product
Adds a new product by ID, name, and price, rejecting duplicate IDs.

### 4️⃣ Search Product
Looks up a single product by ID and returns its details, or a "not found" message.

### 5️⃣ Update Product
In the console version, lets the user choose to update just the name, just the price, or both. The web version updates name and price together.

### 6️⃣ Delete Product
Removes a product from the catalog by ID.

### 7️⃣ 🤖 AI Insights / AI Product Details
Sends a natural-language query to the Groq API and returns an AI-generated response — for example, asking general questions about a product rather than just retrieving its stored name and price.

---

## 🖥️ Console vs. Web Version

| | `app_con.py` (Console) | `gui.py` + `app_web.py` (Web) |
|---|---|---|
| Interface | Terminal menu (`input()` prompts) | Gradio Blocks browser UI |
| Interaction | Numbered menu with a loop | Buttons and textboxes |
| AI feature | "AI Insights" — free-text question to Groq | "AI Product Details" — free-text query to Groq |
| Output | Printed to terminal | Shown in a shared output textbox |

---

## ⚙️ Setup & Local Usage

### 1. Clone the repository
```bash
git clone https://github.com/rupalijain1712/Product_Management_System.git
cd Product_Management_System
```

### 2. Create and activate a virtual environment

It's good practice to isolate this project's dependencies from your system-wide Python packages using a virtual environment.

**Create the environment:**
```bash
python -m venv venv
```

**Activate it:**

Windows (Command Prompt):
```cmd
venv\Scripts\activate.bat
```

Windows (PowerShell):
```powershell
venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
source venv/bin/activate
```

You'll know it worked when your terminal prompt shows `(venv)` at the start of the line. From this point on, every `pip install` and `python` command in this section should be run **with the environment activated**.

To deactivate later, just run:
```bash
deactivate
```

### 3. Install dependencies
```bash
pip install gradio groq
```
*(Note: `requirements.txt` is currently empty — add `gradio` and `groq` to it, or run `pip freeze > requirements.txt` after installing, so `pip install -r requirements.txt` works out of the box for anyone else setting this up.)*

### 4. Set your Groq API key as an environment variable
Both `app_con.py` and `app_web.py` currently use a placeholder string (`'Groq_API_KEY'`) where the real key should go. Replace this with an environment-variable lookup rather than hardcoding a real key:

```python
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
```

Then set the variable before running:

**Windows (PowerShell):**
```powershell
$env:GROQ_API_KEY="your_api_key_here"
```

**macOS/Linux:**
```bash
export GROQ_API_KEY="your_api_key_here"
```

### 5. Run the console version
```bash
python app_con.py
```

### 6. Run the web (Gradio) version
```bash
python gui.py
```
*(Note: `gui.py` currently imports `from app_web1 import *`, but the function file in this repo is named `app_web.py`. Rename the file to `app_web1.py`, or change the import to `from app_web import *`, before running.)*

Gradio will launch a local server and print a URL (typically `http://127.0.0.1:7860`) to open in your browser.

---

## 🔐 Security Note

The Groq API key must be supplied via an environment variable, never hardcoded as a literal string in source code — even a placeholder like `'Groq_API_KEY'` should be replaced with `os.getenv("GROQ_API_KEY")` before this is shared or deployed anywhere public, so a real key is never accidentally committed.

---

## 🚀 Possible Future Improvements

- Fix the `app_web1` / `app_web` import mismatch in `gui.py`
- Populate `requirements.txt` with `gradio` and `groq`
- Add a `.gitignore` that excludes the `venv/` folder, so the virtual environment itself never gets committed to the repo
- Persist product data to a file or database instead of resetting on every run
- Add input validation for non-numeric IDs/prices
- Unify the console and web versions into a single shared module to avoid duplicated logic
- Add product categories and stock quantity tracking

---

## 🧾 Conclusion

The Product Management System shows how the same core CRUD logic can power two very different experiences — a quick terminal dashboard and an interactive Gradio web app — while Groq's Gen AI adds a natural-language layer on top for answering open-ended product questions.

---

<div align="center">

## ⭐ Project Outcome

**A dual-interface (console + web) product management system in Python, enhanced with Groq Gen AI insights.**

</div>
