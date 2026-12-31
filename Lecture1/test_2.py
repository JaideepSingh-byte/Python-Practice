from P2 import check_year

def test_year():
    for i in [2000, 2004]:
        assert check_year(i) == "Leap"
        assert check_year(i+1) == "Not Leap"
