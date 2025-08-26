def my_function():
    print("print #1:", my_list_1)
    print("print #2:", my_list_2)
    my_list_1 = [0, 1] # <-- penugasan ulang (assignment)
    print("print #3:", my_list_1)
    print("print #4:", my_list_2)

my_list_2 = [2, 3]
my_function(my_list_2)
print("print #5:", my_list_2)