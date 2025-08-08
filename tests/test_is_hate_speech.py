import pytest
from project.helpers import is_hate_speech  

#Tuple with a 20 different tests 
@pytest.mark.parametrize("text, expected", [
    ("These look great!", False),
    ("Thanks for the shoes, I love them!", False),
    ("Shall we meet at Bugis MRT? So excited to tryyy", False),
    ("You always offer the best deals", False),
    ("Those niggar pair of shoes suck", True),
    ("You motherfucker ugly shoe sellers", True),
    ("You are the worse seller", True),
    ("Go back to India!! YOU DONT BELONG HERE", True),
    ("Scammer! You lying about shoes", True),
    ("I think your shoes are really ugly. You should just leave", True), 
    ("I think your shoes are too expensive. Can it be cheaper?", False),
    ("You should really try selling more womens shoes", False),
    ("I would appreciate it if you are less rude to me.", False),
    ("You bitch MANCHILD LEAVE THIS PLATFORM", True), 
    ("Lets meet at Orchard road later!", False),
    ("You Ching chong ling long seller", True),
    #Edge Cases for texts that are obviously not messages 
    ("", False),
    ("   ", False),
    ("...", False),
    ("123", False),
])
def test_is_hate_speech(text, expected):
    assert is_hate_speech(text) == expected, f"Expected {expected} but got {not expected} for text: {text}"

