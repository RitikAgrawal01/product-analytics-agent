from langchain.tools import tool
import pandas as pd

@tool
def query_catalog(query: str):
    """Searches the product catalog for specific items, stock levels, or categories."""
    df = pd.read_csv("data/product_catalog.csv")
    # Simple logic: in a real app, this might be a SQL query or Vector Search
    result = df[df['name'].str.contains(query, case=False)]
    return result.to_dict(orient="records")

@tool
def get_product_trends(metric: str):
    """Analyzes trends like 'best selling', 'low stock', or 'price changes'."""
    # Dummy logic for demonstration
    return f"Currently, 'Electronics' is seeing a 20% spike in 'best selling' trends."