import pytest

@pytest.fixture()
def precondition():
    print("i am in precondition")

def test_firstMethods():
    print("second testcase")

@pytest.mark.regression
def test_firstMethods_3():
    print("second testcase")

@pytest.mark.sample
def test_firstMethods_2():
    print("second testcase")


@pytest.mark.sample1
def test_firstMethods_5(precondition):
    print("5th testcase")


@pytest.mark.sample1
def test_firstMethods_6(precondition):
    print("6th testcase")