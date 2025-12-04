# If the condition is false, an AssertionError is raised with the specified message.
# AssertionError is built-in Exception

def assert_test(x):
    assert x == 0, "x should be zero"

try:
    assert_test(1)
except AssertionError as e:
    print(f"AssertionError caught: {e}")