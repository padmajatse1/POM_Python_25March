import pytest
def test_firstMethods():
    print("first testcase")

@pytest.mark.sample
@pytest.mark.order(-2)
def test_secondMethods():
    l1=[1,2]
    print("first testcase 1")
    print(l1[0])

@pytest.mark.sample
@pytest.mark.regression
@pytest.mark.order(2)
def test_firstMethods_1():
    print("firstMethods_1")

@pytest.mark.sample
@pytest.mark.order(1)
def test_firstMethods_2():
    print("firstMethods_2")

@pytest.mark.skip
def test_firstMethods_3():
    print("first testcase skipping")