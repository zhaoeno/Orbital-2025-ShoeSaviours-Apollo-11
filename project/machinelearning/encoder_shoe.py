#Encode both filter and shoe objects to compare 

#Function to encode filters
def encode_filters(filters):
    return {
        "price": encode_price(filters.get("price")),
        "size": encode_size(filters.get("size"), filters.get("size_system")),
        "condition": encode_condition(filters.get("condition")),
        "shoe_type": encode_shoe_type(filters.get("shoe_type")),
        "audience": encode_audience(filters.get("audience")),
    }
    
    

def encode_shoe(shoe):
    return {
        "price": encode_price(shoe.price), 
        "size": encode_size(shoe.size, shoe.size_system),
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
        }.get(price, None)
    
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
        return None

#Attempt to conert to float impt to convert base on the size and type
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
        return (size - 33) / 1.27  
    else:
        return size 
    

def encode_condition(condition):
    return {
        "New": 0,
        "Somewhat New": 1,
        "Somewhat Worn": 2,
        "Worn": 3
    }.get(condition, None)

def encode_shoe_type(shoe_type):
    return {
        "Sneakers": 0,
        "Sandals": 1,
        "Formal": 2,
        "Boots": 3,
        "Professional": 4,
        "Casual": 5
    }.get(shoe_type, None)

def encode_audience(audience):
    return {
        "Men": 0,
        "Women": 1,
        "Unisex": 2,
        "Kids": 3
    }.get(audience, None)