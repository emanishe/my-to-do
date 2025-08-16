FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH):
    """ Return the text in file and return
        the list of to do items in the file
     """
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local
#print(help(get_todos()))
# this behaves as a procedure as there i no return
def write_todos(todos_arg,filepath=FILEPATH):
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)

text = """
These are benefits of having custom def functions 
1) can have own logic built
2) customise as per need
3) Common place to manage
"""

# name will be main when self executed
# else it will be functions or module name
print(__name__)
if __name__ == "__main__":
    print(get_todos())