def decorator(func):
    def wrapper():
        print("Func start")
        func()
        print("Func end")
    return wrapper
@decorator
def myFunc():
    print("Func...")
myFunc()