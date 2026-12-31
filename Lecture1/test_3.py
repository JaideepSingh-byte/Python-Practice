from P3 import check

def test_grade():
    assert check(100) == 'A'
    assert check(91) == 'A'
    assert check(90) == 'B'
    assert check(81) == 'B'
    assert check(80) == 'C'
    assert check(71) == 'C'
    assert check(70) == 'D'
    assert check(61) == 'D'
    assert check(60) == 'F'
    assert check(101) == 'Invalid score'