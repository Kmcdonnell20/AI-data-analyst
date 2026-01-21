# 🤖 Automated Data Analyst AI

An intelligent data analysis agent powered by Claude AI that answers natural language questions about your CSV/Excel data.

Ask questions like "What's the total revenue?" or "Show me the top 5 products" and the AI generates and executes the analysis code for you.

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd ai_data_analyst

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Key

```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your Claude API key
# Get your key from: https://console.anthropic.com/settings/keys
```

Your `.env` file should look like:
```
ANTHROPIC_API_KEY=sk-ant-api03-your-actual-key-here
```

### 3. Run the AI

**Interactive Mode:**
```bash
python main.py
```

**Quick Analysis:**
```bash
python quick_analyze.py data/your_file.csv
```

**Programmatic Usage:**
```python
from main import DataAnalystAI

analyst = DataAnalystAI()
analyst.load_file("data/sample_sales.csv")
result = analyst.analyze_query("What's the total revenue?")
print(result)
```

## 💬 Example Questions

### Sales Data
- "What's the total revenue?"
- "What's the average price by category?"
- "Show me the top 5 products"
- "Which category has the highest sales?"

### Employee Data
- "What's the average salary by department?"
- "How many employees in each department?"
- "Who has the highest performance rating?"

### Exploratory
- "What information is on here?"
- "Show me all the data"
- "What columns do we have?"

## 📁 Project Structure

```
ai_data_analyst/
├── data/                    # CSV/Excel files
│   └── sample_sales.csv     # Example dataset
├── tools/                   # Analysis utilities
│   └── analysis_tools.py    # Header extraction & data tools
├── main.py                  # Core AI application
├── quick_analyze.py         # Quick analysis script
├── requirements.txt         # Python dependencies
├── .env.example             # API key template
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## 🔧 How It Works

1. **Load Data** - The AI loads your CSV/Excel file
2. **Understand Structure** - Analyzes columns, data types, and sample data
3. **Natural Language** - You ask questions in plain English
4. **Code Generation** - Claude AI generates Python pandas code
5. **Execute & Display** - Runs the code and shows results

## 📊 Sample Data Included

### `sample_sales.csv`
Product sales data with columns: Date, Product, Category, Price, Quantity, Total

Try questions like:
- "What's the total revenue?" → $3,740.21
- "What percentage comes from Electronics?" → 74.85%
- "Show products over $100" → Displays 4 premium products

## 🔒 Security

**⚠️ IMPORTANT: Protect Your API Key**

- ✅ API key is stored in `.env` (correct practice)
- ✅ `.env` is in `.gitignore` (never committed)
- ✅ Use `.env.example` as a template when sharing
- ❌ **NEVER** commit `.env` to git
- ❌ **NEVER** share your `.env` file

**If your key is exposed:**
1. Go to https://console.anthropic.com/settings/keys
2. Delete the compromised key
3. Generate a new one
4. Update your `.env` file

See `SECURITY.md` for detailed security information.

## 🛠️ Usage Examples

### Example 1: Interactive Chat
```bash
$ python main.py

✓ Successfully loaded: sample_sales.csv
  Rows: 10, Columns: 6

You: What's the total revenue?
AI: 3740.21

You: Which product sold the most?
AI: Laptop (2 units, $1,999.98 total)
```

### Example 2: Analyze Your Own File
```python
from main import DataAnalystAI

analyst = DataAnalystAI()
analyst.load_file("data/my_sales_data.csv")

# Get insights
total = analyst.analyze_query("What's the total revenue?")
avg = analyst.analyze_query("What's the average order value?")
top_products = analyst.analyze_query("Show top 5 products by revenue")

print(f"Total: ${total}")
print(f"Average: ${avg}")
print(top_products)
```

### Example 3: Quick Analysis
```bash
# Analyze any CSV file quickly
python quick_analyze.py data/employee_data.csv
```

## 📝 Adding Your Own Data

1. **Place your CSV file in the `data/` folder**
   ```
   data/my_data.csv
   ```

2. **Load it in the code**
   ```python
   analyst.load_file("data/my_data.csv")
   ```

3. **Ask questions!**
   ```python
   analyst.chat()
   ```

**CSV Requirements:**
- First row should contain column headers
- Use consistent data types in each column
- Avoid special characters in column names (use underscores)

## 🎯 Features

- ✅ Natural language query understanding
- ✅ Automatic Python code generation
- ✅ Support for CSV and Excel files
- ✅ Interactive chat mode
- ✅ Single-query mode
- ✅ Smart exploratory question handling
- ✅ Data type detection
- ✅ Sample data preview

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License - Feel free to use this project for your own data analysis needs!

## 🐛 Troubleshooting

**"Error: API key not found"**
- Make sure `.env` file exists
- Check that `ANTHROPIC_API_KEY` is set correctly

**"File not found"**
- Verify the file path is correct
- Make sure file is in the `data/` folder

**"Invalid syntax" errors**
- Try rephrasing your question
- Be more specific about what you want

**Need help?** Open an issue on GitHub!

## 🙏 Credits

Powered by:
- [Claude AI](https://www.anthropic.com/) - Natural language processing
- [Pandas](https://pandas.pydata.org/) - Data analysis
- [Python-dotenv](https://github.com/theskumar/python-dotenv) - Environment management
