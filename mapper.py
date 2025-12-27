import pandas as pd

product_master = pd.read_csv("data/product_master.csv")

def map_products(order):
    for row in order:
        match = product_master[
            product_master["description"] == row["product_description"]
        ]
        row["erp_code"] = match.iloc[0]["erp_code"] if not match.empty else ""
    return order
