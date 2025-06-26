#Encode both filter and shoe objects to compare 

#Function to encode filters
def encode_filters(filters):
    return {
        "price": encode_price(filters.get("price")),
        "size": encode_size(filters.get("size")),
        "size_system": encode_size_system(filters.get("size_system")),
        "condition": encode_condition(filters.get("condition")),
        "shoe_type": encode_shoe_type(filters.get("shoe_type")),
        "audience": encode_audience(filters.get("audience")),
    }

def encode_shoe(shoe):
    return {
        "price": encode_price(shoe.price), 
        "size": encode_size(shoe.size),
        "size_system": encode_size_system(shoe.size_system),
        "condition": encode_condition(shoe.condition),
        "shoe_type": encode_shoe_type(shoe.shoe_type),
        "audience": encode_audience(shoe.audience),
    }


#Helper functions
#Either send by string from frontend or from db 
def encode_price(price):
    if isinstance(price, str):
        return {
            "Below 50": 0,
            "Below 100": 1,
            "Below 500": 2,
            "Above 500": 3
        }.get(price, -1)
    
    try:
        price = float(price)
        if price < 50:
            return 0
        elif price < 100:
            return 1
        elif price < 500:
            return 2
        else:
            return 3
    except:
        return -1

#Attempt to conert to float   
def encode_size(size):
    try:
        return float(size)
    except:
        return -1

#All these categorical so just number them
def encode_size_system(system):
    return {
        "US": 0,
        "UK": 1,
        "EU": 2
    }.get(system, -1)

def encode_condition(condition):
    return {
        "New": 0,
        "Somewhat New": 1,
        "Somewhat Worn": 2,
        "Worn": 3
    }.get(condition, -1)

def encode_shoe_type(shoe_type):
    return {
        "Sneakers": 0,
        "Sandals": 1,
        "Formal": 2,
        "Boots": 3,
        "Professional": 4,
        "Casual": 5
    }.get(shoe_type, -1)

def encode_audience(audience):
    return {
        "Men": 0,
        "Women": 1,
        "Unisex": 2,
        "Kids": 3
    }.get(audience, -1)