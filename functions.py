def get_todos(filepath= "todos.txt"):
    #this below is a docstring explaining function:
    """ Read the text file and return a list of the todos """
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local


def write_todos(todos_arg,filepath="todos.txt"):
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)


# this if conditional block shows what only admin can see.

if __name__ == '__main__':
    print("Hello")
    print(get_todos())
