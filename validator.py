def validate_order(order):
    warnings = []

    for row in order:
        if not row.get("batch"):
            warnings.append("Batch number missing")

        if not row.get("erp_code"):
            warnings.append("ERP code not mapped")

    return order, warnings
    