import pytest
from project.machinelearning.shoerecommendar import recommend_shoes

#Make a SampleShoe class
class SampleShoe:
    def __init__(self, price, size, size_system, condition, shoe_type, audience):
        self.price = price
        self.size = size
        self.size_system = size_system
        self.condition = condition
        self.shoe_type = shoe_type
        self.audience = audience

    def __eq__(self, other):
        if not isinstance(other, SampleShoe):
            return False
        return (self.price == other.price and
                self.size == other.size and
                self.size_system == other.size_system and
                self.condition == other.condition and
                self.shoe_type == other.shoe_type and
                self.audience == other.audience)

    def __hash__(self):
        return hash((self.price, self.size, self.size_system, self.condition, self.shoe_type, self.audience))
    
    def __repr__(self):
        return (f"TestShoe(price={self.price}, size={self.size}, size_system='{self.size_system}', "
                f"condition='{self.condition}', shoe_type='{self.shoe_type}', audience='{self.audience}')")

#Define list of shoes
@pytest.fixture
def shoes():
    return [
        SampleShoe(500, 7, 'US', 'New', 'Formal', 'Women'),
        SampleShoe(450, 38, 'EU', 'New', 'Boots', 'Women'),
        SampleShoe(520, 39, 'EU', 'New', 'Professional', 'Women'),
        SampleShoe(480, 6, 'UK', 'Somewhat New', 'Sneakers', 'Women'),
        SampleShoe(510, 40, 'EU', 'New', 'Casual', 'Women'),
        SampleShoe(100, 8, 'US', 'New', 'Casual', 'Men'),
        SampleShoe(90, 41, 'EU', 'Somewhat Worn', 'Boots', 'Men'),
        SampleShoe(70, 7, 'UK', 'New', 'Sneakers', 'Kids'),
        SampleShoe(80, 39, 'EU', 'New', 'Sandals', 'Kids'),
        SampleShoe(110, 9, 'US', 'Somewhat New', 'Casual', 'Men'),
        SampleShoe(15, 6, 'UK', 'Worn', 'Casual', 'Men'),
        SampleShoe(18, 38, 'EU', 'Worn', 'Sandals', 'Men'),
        SampleShoe(22, 39, 'EU', 'Somewhat Worn', 'Sneakers', 'Unisex'),
        SampleShoe(20, 6, 'UK', 'Worn', 'Casual', 'Unisex'),
        SampleShoe(25, 7, 'US', 'Somewhat Worn', 'Sneakers', 'Men'),
        SampleShoe(17, 7, 'US', 'Worn', 'Boots', 'Men'),
        SampleShoe(19, 38, 'EU', 'Worn', 'Sneakers', 'Men'),
        SampleShoe(21, 39, 'EU', 'Worn', 'Sandals', 'Unisex'),
        SampleShoe(23, 40, 'EU', 'Somewhat Worn', 'Casual', 'Men'),
        SampleShoe(16, 6, 'UK', 'Worn', 'Sneakers', 'Men'),
        SampleShoe(150, 7, 'US', 'New', 'Formal', 'Women'),
        SampleShoe(140, 38, 'EU', 'New', 'Boots', 'Women'),
        SampleShoe(155, 39, 'EU', 'New', 'Professional', 'Women'),
        SampleShoe(145, 6, 'UK', 'Somewhat New', 'Sneakers', 'Women'),
        SampleShoe(160, 40, 'EU', 'New', 'Casual', 'Women'),
        SampleShoe(130, 8, 'US', 'New', 'Casual', 'Men'),
        SampleShoe(120, 41, 'EU', 'Somewhat Worn', 'Boots', 'Men'),
        SampleShoe(110, 7, 'UK', 'New', 'Sneakers', 'Kids'),
        SampleShoe(115, 39, 'EU', 'New', 'Sandals', 'Kids'),
        SampleShoe(140, 9, 'US', 'Somewhat New', 'Casual', 'Men'),
        SampleShoe(300, 7, 'US', 'New', 'Formal', 'Women'),
        SampleShoe(280, 38, 'EU', 'New', 'Boots', 'Women'),
        SampleShoe(320, 39, 'EU', 'New', 'Professional', 'Women'),
        SampleShoe(290, 6, 'UK', 'Somewhat New', 'Sneakers', 'Women'),
        SampleShoe(310, 40, 'EU', 'New', 'Casual', 'Women'),
        SampleShoe(110, 8, 'US', 'New', 'Casual', 'Men'),
        SampleShoe(175, 41, 'EU', 'Somewhat Worn', 'Boots', 'Men'),
        SampleShoe(160, 7, 'UK', 'New', 'Sneakers', 'Kids'),
        SampleShoe(165, 39, 'EU', 'New', 'Sandals', 'Kids'),
        SampleShoe(190, 9, 'US', 'Somewhat New', 'Casual', 'Men'),
    ]

@pytest.fixture
#Rich women who has expensive taste
def filters_person1():
    return [
        {'price': 500, 'size': 7, 'size_system': 'US', 'condition': 'New', 'shoe_type': 'Formal', 'audience': 'Women'},
        {'price': 450, 'size': 38, 'size_system': 'EU', 'condition': 'New', 'shoe_type': 'Boots', 'audience': 'Women'},
        {'price': 520, 'size': 39, 'size_system': 'EU', 'condition': 'New', 'shoe_type': 'Professional', 'audience': 'Women'},
        {'price': 480, 'size': 6, 'size_system': 'UK', 'condition': 'Somewhat New', 'shoe_type': 'Sneakers', 'audience': 'Women'},
        {'price': 510, 'size': 40, 'size_system': 'EU', 'condition': 'New', 'shoe_type': 'Casual', 'audience': 'Women'}
    ]

@pytest.fixture
#Middle class dad with child 
def filters_person2():
    return [
        {'price': 100, 'size': 8, 'size_system': 'US', 'condition': 'New', 'shoe_type': 'Casual', 'audience': 'Men'},
        {'price': 90, 'size': 41, 'size_system': 'EU', 'condition': 'Somewhat Worn', 'shoe_type': 'Boots', 'audience': 'Men'},
        {'price': 70, 'size': 7, 'size_system': 'UK', 'condition': 'New', 'shoe_type': 'Sneakers', 'audience': 'Kids'},
        {'price': 80, 'size': 39, 'size_system': 'EU', 'condition': 'New', 'shoe_type': 'Sandals', 'audience': 'Kids'},
        {'price': 110, 'size': 9, 'size_system': 'US', 'condition': 'Somewhat New', 'shoe_type': 'Casual', 'audience': 'Men'}
    ]

@pytest.fixture
#Prudent male college student wanting to save money
def filters_person3():
    return [
        {'price': 15, 'size': 6, 'size_system': 'UK', 'condition': 'Worn', 'shoe_type': 'Casual', 'audience': 'Men'},
        {'price': 18, 'size': 38, 'size_system': 'EU', 'condition': 'Worn', 'shoe_type': 'Sandals', 'audience': 'Men'},
        {'price': 22, 'size': 39, 'size_system': 'EU', 'condition': 'Somewhat Worn', 'shoe_type': 'Sneakers', 'audience': 'Unisex'},
        {'price': 20, 'size': 6, 'size_system': 'UK', 'condition': 'Worn', 'shoe_type': 'Casual', 'audience': 'Unisex'},
        {'price': 25, 'size': 7, 'size_system': 'US', 'condition': 'Somewhat Worn', 'shoe_type': 'Sneakers', 'audience': 'Men'}
    ]

#Helper function for test cases later. 
def _shoe_matches_filters(shoe, filters):
    relevant_filters = [f for f in filters if f['audience'] == shoe.audience]
    if not relevant_filters:
        return False

    for f in relevant_filters:
        size_tolerance = 1 if shoe.size_system in ['US', 'UK'] else 2
        size_matches = abs(shoe.size - f['size']) <= size_tolerance
        #Can recommend cheaper shoes but expensive shoes can only be 30% more expensive
        price_matches = shoe.price <= f['price'] * 1.3 

        if size_matches and price_matches:
            return True
    return False

#Run the same test 3 times but for different person with different filters  
@pytest.mark.parametrize("filters", ["filters_person1", "filters_person2", "filters_person3"])
def test_recommend_shoes(shoes, request, filters):
    filters_data = request.getfixturevalue(filters)
    recommended = recommend_shoes(shoes, filters_data, top_k=5)
    assert recommended, "Expected some shoes to be recommended"

    for shoe in recommended:
        assert _shoe_matches_filters(shoe, filters_data), f"Shoe {shoe} does not match"

#Edge Case: User with no history 
def test_no_history_returns_first_k(shoes):
    recommended = recommend_shoes(shoes, [], top_k=5)
    assert recommended == shoes[:5], "Without any filter history, should return first k shoes"

#No shoes in the database
def test_empty_shoes_returns_empty():
    recommended = recommend_shoes([], [], top_k=5)
    assert recommended == [], "Without any shoes, should return empty list"

