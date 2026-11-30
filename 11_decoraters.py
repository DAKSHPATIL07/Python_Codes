# decorater example
'''
def my_decorator(func):
    def wrapper():
        print("Before Function")
        func()
        print("After Function")
    return wrapper

@my_decorator
def hello():
    print("Hello World!")

hello()

'''

from curses import wrapper


def change_function(func):
    def inner():
        print("Before Function")
        func()
        print("After Function")
    return inner



