from lib.most_often import MostOften
"""

"""

def test_mo_instantiate_list_with_one_item_the_most():
    my_list = ['banana','oranges','banana','banana']
    most_often = MostOften(my_list)
    result = most_often.get_most_often()
    assert result == 'banana'

def test_mo_instantiate_with_an_empty_list():
    my_list = []
    most_often = MostOften(my_list)
    result = most_often.get_most_often()
    assert result == "no clear winner"

def test_mo_instantiate_with_a_list_with_no_clear_winner():
    my_list = ['banana','oranges','apple']
    most_often = MostOften(my_list)
    result = most_often.get_most_often()
