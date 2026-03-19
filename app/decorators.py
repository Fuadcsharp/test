"""def fancy(log):
    def decorater():
        print("+"*10)
        log()
        print("+"*10)
    return decorater

@fancy
def log():
    print("decorated!")

log()"""
def custom_fence(fence:str="+"):
    def add_fence(func):
        def wrapper(text:str):
            print(fence*len(text))
            func(text)
            print(fence*len(text))
        return wrapper
    return add_fence

@custom_fence("-")
def log(text:str):
    print(text)

log("baloon")