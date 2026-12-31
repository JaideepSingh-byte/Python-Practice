from P1 import sign, parity

def test_sign():
    for i in range(3):
        assert sign(i+1) == "Positive"
        assert sign(-1*(i+1)) == "Negative"
    assert sign(0) == "Zero"


def test_parity():
    for i in range(3):
        assert parity(2*i) == "Even"
        assert parity(2*i - 1) == "Odd"