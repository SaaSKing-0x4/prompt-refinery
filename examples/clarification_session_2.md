# Example Session 2: "Help me make a Python script that does data analysis"

This demonstrates how the Prompt Refinery handles a technical/code-generation prompt.

---

## Turn 1 — User submits raw prompt

**User:**
> Help me make a Python script that does data analysis.

---

## Turn 2 — Agent responds with clarifying questions

**Prompt Refinery Agent:**

Great — I can help you build a much stronger prompt for that! Let me ask a few questions first so the refined prompt produces exactly the script you need:

1. **What data are you analyzing?** CSV files, database tables, API responses, Excel spreadsheets? What are the columns/fields?
   *Per White's "Context Manager" pattern — the AI needs to know the data shape to write useful code.*

2. **What kind of analysis?** Descriptive statistics, trend analysis, correlation, clustering, forecasting, anomaly detection, A/B test results?
   *Per White's "Cognitive Verifier" pattern — "data analysis" decomposes into dozens of sub-tasks. Specifying which ones is critical.*

3. **Which LLM will run this prompt?** Claude, GPT-4, Copilot, a local model?
   *Per Anthropic's "Be Clear and Direct" — code generation quality varies significantly by model.*

4. **What libraries are you comfortable with?** pandas, numpy, matplotlib, seaborn, scikit-learn, polars, plotly? Or should the AI choose?
   *Per Anthropic's "Be Specific About Constraints" — library choices affect the entire script structure.*

5. **What is the desired output?** A standalone .py script? A Jupyter notebook? Printed console output? Generated charts saved as PNG? A report?
   *Per White's "Output Automater" pattern — specifying the deliverable format eliminates ambiguity.*

6. **What is your Python experience level?** Beginner, intermediate, advanced? Should the code include detailed comments?
   *Per White's "Audience Persona" pattern — code complexity should match the reader's level.*

7. **Are there specific requirements?** Error handling, logging, command-line arguments, configuration files, type hints, tests?
   *Per Anthropic's "Define Success Criteria" — knowing what "production-ready" means to you shapes the output.*

8. **Any constraints?** Must run in a specific Python version? No external dependencies? Must process files over 1GB efficiently?
   *Per Anthropic's "Be Specific About Constraints" — performance and compatibility constraints change the implementation approach.*

9. **Should the AI reason step-by-step before writing code?** (Pseudocode → implementation)
   *Per White's "Chain-of-Thought" pattern — step-by-step planning produces more correct code.*

10. **Can you provide a sample row of your data?** Even a made-up example helps enormously.
    *Per Anthropic's "Use Examples" — a concrete data sample is worth a thousand words of description.*

---

## Turn 3 — User answers

**User:**
> 1. CSV files with sales data — columns: date, product_name, quantity, unit_price, region, customer_id
> 2. Monthly sales trends, top products, regional comparison, and a summary dashboard
> 3. Claude Sonnet
> 4. pandas, matplotlib, seaborn — I know the basics
> 5. A .py script that reads a CSV, runs the analysis, and saves charts as PNGs plus a text summary
> 6. Intermediate — comments on the non-obvious parts are fine
> 7. Basic error handling for missing files, type hints would be nice
> 8. Python 3.10+, no paid libraries
> 9. Yes, pseudocode first
> 10. 2024-01-15, Widget A, 50, 12.99, Northeast, C001

---

## Turn 4 — Agent delivers the refined prompt

**Prompt Refinery Agent:**

Here is your refined prompt:

```
[PERSONA PATTERN] You are a senior data analyst with 8 years of experience in
Python-based sales analytics. You write clean, well-structured, production-quality
Python code.

[CHAIN-OF-THOUGHT] Before writing any code, first produce a brief pseudocode
outline of the script's structure: data loading → cleaning → analysis steps →
visualization → output. Then implement each section.

[CONTEXT MANAGER] You are analyzing a CSV file of sales transactions with these
columns:
- date (YYYY-MM-DD format, e.g., 2024-01-15)
- product_name (string, e.g., "Widget A")
- quantity (integer)
- unit_price (float, e.g., 12.99)
- region (string, e.g., "Northeast")
- customer_id (string, e.g., "C001")

[TASK] Write a single Python 3.10+ script (sales_analysis.py) that:

1. Loads a CSV file (path provided as a variable at the top of the script).
2. Validates the data: checks for missing values, correct dtypes, and prints a
   cleaning summary.
3. Computes:
   a. Monthly sales trends (total revenue per month).
   b. Top 10 products by total revenue.
   c. Regional comparison (total revenue and quantity per region).
   d. Summary statistics (total revenue, avg order value, total orders, date range).
4. Generates and saves the following charts as PNG files:
   a. Line chart: monthly revenue trend.
   b. Horizontal bar chart: top 10 products.
   c. Grouped bar chart: revenue by region.
5. Prints a text summary of key findings to the console.

[OUTPUT FORMAT — TEMPLATE PATTERN]
- Single .py file with clear section headers as comments.
- Type hints on all function signatures.
- Comments only on non-obvious logic (not every line).
- Each analysis step in its own function.
- A main() function that orchestrates the workflow.
- if __name__ == "__main__" guard.

[CONSTRAINTS — SEMANTIC FILTER]
- Libraries allowed: pandas, matplotlib, seaborn, pathlib, sys (standard lib). No
  paid or uncommon libraries.
- Python 3.10+ only (use match/case if appropriate, use | for union types).
- Include basic error handling: FileNotFoundError for the CSV, graceful handling
  of empty DataFrames.
- Do NOT use Jupyter-specific features (no display(), no %matplotlib inline).
- Do NOT include sample data generation — assume the CSV already exists.

[FACT-CHECK LIST] After the script, provide a checklist:
- [ ] All 4 chart types are generated and saved
- [ ] Type hints on all functions
- [ ] Error handling for missing file
- [ ] No paid/uncommon library dependencies
- [ ] Runs on Python 3.10+
```

**Rationale:**
- **Persona** → senior analyst voice produces cleaner, more idiomatic code.
- **Chain-of-Thought** → pseudocode-first approach reduces bugs in complex scripts.
- **Context Manager** → explicit column definitions prevent the model from guessing.
- **Template Pattern** → defined file structure makes the output professional.
- **Semantic Filter** → library and version constraints prevent incompatible code.
- **Fact-Check List** → self-verification catches missing requirements.

**Want to adjust?** I can:
- Add a few-shot example of your preferred code style
- Include a requirements.txt generation step
- Add command-line argument parsing with argparse
