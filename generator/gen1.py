# A function is paused at yield
# Normal close() of the generator won't run any further codes after the yield

def gen():
    print("Generator Start")
    yield "Yield"
    print("Generator End")

g = gen()
print(next(g))
print("-----")

print("Do something else")
print("Doing more work")
print("-----")

# This won't print "Generator End"
# This will just close the generator (Exit the function)
g.close()
print("-----")

print("After closing the generator")