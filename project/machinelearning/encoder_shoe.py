def encode_filters(filters):
    return (
        [encode_price(filters.get("price"))] +
        [encode_size(filters.get("size"), filters.get("size_system"))] +
        [encode_condition(filters.get("condition"))] +
        encode_shoe_type(filters.get("shoe_type")) +
        encode_audience(filters.get("audience"))
    )

def encode_shoe(shoe):
    return (
        [encode_price(shoe.price)] +
        [encode_size(shoe.size, shoe.size_system)] +
        [encode_condition(shoe.condition)] +
        encode_shoe_type(shoe.shoe_type) +
        encode_audience(shoe.audience)
    )

#Edited such that the gap between numbers such as 499 and 500 no longer exagerrated
def encode_price(price):
    try:
        price = float(price)
    except (TypeError, ValueError):
        mapping = {
            "Below 50": 25,
            "Below 100": 75,
            "Below 500": 300,
            "Above 500": 750
        }
        price = mapping.get(price, 300)
    max_price = 1000
    return min(price, max_price) / max_price

#Refix the sixing 
def encode_size(size, size_system):
    try:
        size = float(size)
    except:
        return -1
    if size_system == 'US':
        return size
    elif size_system == 'UK':
        return size + 1
    elif size_system == 'EU':
        return size - 32
    else:
        return size

def encode_condition(condition):
    return {
        "New": 0,
        "Somewhat New": 1,
        "Somewhat Worn": 2,
        "Worn": 3
    }.get(condition, 1)

#6 dimensional one hot encoding
def encode_shoe_type(shoe_type):
    types = ["Sneakers", "Sandals", "Formal", "Boots", "Professional", "Casual"]
    return [1 if shoe_type == t else 0 for t in types]

#4-dimensional one hot encoding
def encode_audience(audience):
    groups = ["Men", "Women", "Unisex", "Kids"]
    return [1 if audience == g else 0 for g in groups]

