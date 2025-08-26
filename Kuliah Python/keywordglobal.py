var = 1
def my_function():
    global var
    var = 2
    print("Apakah saya tahu variabel itu?", var)

my_function()
print(var)