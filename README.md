# 📦 Inventory Assistance System
Rule Based Closed Domain -  Inventory Assistance Chatbot 
# 📦 Inventory Assistance System
---

## ✨ Features

- 🏭 **Supplier Part Search** - By supplier/site or part number
- 📋 **Purchase Order Search** - By PO or requisition number
- 📄 **Item Search** - By item number, category, or AI description
- 📦 **Stock Search** - By item, AI description, or location
- 🧠 **AI Description Search** - spaCy NLP understands context
- 🔐 **Excel Login** - Simple username/password authentication

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 2. Create Users Excel
Create `users.xlsx` with columns: `username`, `password`

| username | password |
|----------|----------|
| admin    | admin123 |

### 3. Configure CSV Path
Edit `app/data/loader.py` line 9:
```python
base_path = r"C:\YOUR\PATH\TO\files_csv"
```

### 4. Run
```bash
streamlit run <path> main.py
```

---

## 📦 Dependencies

Install: `pip install -r requirements.txt`
Download spaCy model: `python -m spacy download en_core_web_sm`

---
## 📁 Required Files

### CSV Data (in `files_csv/` folder):
- **purchase_orders.csv** - Supplier, site, item, PO, requisition data
- **item.csv** - Item numbers, categories, descriptions
- **stock.csv** - Stock items, quantities, locations
- **sourcing.csv** - (Loaded but optional)

### Excel Authentication:
- **users.xlsx** - Username and password columns (you create this locally)

---

## 🛠️ Troubleshooting

| Issue | Solution |
|-------|----------|
| "Excel file not found" | Create `users.xlsx` with `username` and `password` columns |
| "No data loaded" | Check CSV path in `loader.py` |
| "Invalid login" | Check Excel spelling (usernames case-insensitive, passwords case-sensitive) |
| Import errors | `pip install -r requirements.txt` |
| spaCy errors | `python -m spacy download en_core_web_sm` |

---
## 🧠 AI Features

**spaCy NLP used ONLY for:**
- Item description search
- Stock description search

**Everything else uses simple matching:**
- Dropdowns (supplier, site, category, location)
- Part numbers, PO numbers, item numbers

---

## 📋 Summary

- ✅ 4 search flows, 12 search types
- ✅ AI-powered description search
- ✅ Excel authentication
- ✅ Modular architecture
- ✅ Ready for internal business use

🚀 **Install in 5 minutes!**