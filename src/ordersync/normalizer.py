def normalize_text(value: str) -> str:
    # .split() removes extra spaces; join puts single spaces back
    return " ".join(value.split())

def normalize_sku(sku: str) -> str:
    normalized = sku.strip().upper()
    if not normalized:
        raise ValueError("SKU cannot be empty after stripping.")
    return normalized

def normalize_currency(code: str) -> str:
    normalized = code.strip().upper()
    if len(normalized) != 3 or not normalized.isalpha() or not normalized.isascii():
        raise ValueError(f"Invalid currency code: {code!r}")
    return normalized

def normalize_price_string(price: str) -> str:
    normalized = price.replace(",", "").strip()
    if not normalized:
        raise ValueError("Price cannot be empty after stripping and removing commas.")
    return normalized