# gen2 and gen3 are comparison

def gen():
    print("Generator Start")
    try:
        yield print("Yield")
    except GeneratorExit:
        print("Generator is being closed")
    finally:
        print("Generator End Cleanup")


print(next(gen()))
print("-----")

# When a generator is not assigned to a variable, it is immediately garbage collected
# That's why the close() is called automatically
# Yield returns first, then garbage collected(finally part run), then the returned "None" is printed
'''$ python generator/gen3.py 
Generator Start
Yield
Generator is being closed
Generator End Cleanup
None
-----'''