# gen2 and gen3 are comparison

def gen():
    print("Generator Start")
    try:
        yield print("Yield")
    except GeneratorExit:
        print("Generator is being closed")
    finally:
        print("Generator End Cleanup")

g = gen()
print(next(g))
print("-----")
g.close()
print("-----")

# Generator function returns iterator object
# When the object is stored in a variable, generator will wait for the close() call
# or will be closed automatically when the object is garbage collected(at the end of the program) 
'''$ python generator/gen2.py
Generator Start
Yield
None
-----
Generator is being closed
Generator End Cleanup
-----'''