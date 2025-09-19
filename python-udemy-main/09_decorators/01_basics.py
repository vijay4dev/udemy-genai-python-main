from functools import wraps   # wraps use hota hai taaki original function ka naam/docstring preserve ho

def my_decorator(func):       # yeh decorator hai jo ek function ko as input lega
    @wraps(func)              # yeh ensure karega ki wrapper ke jagah original func ka naam/doxstring dikhe
    def wrapper():            # wrapper = naya function jo extra code add karega
        print("Before function runs")   # asli function se pehle chalega
        func()                          # yahaan asli function call hoga
        print("After function runs")    # asli function ke baad chalega
    return wrapper            # wrapper ko return kar rahe hain (decorated version)

@my_decorator                 # iska matlab hai greet = my_decorator(greet)
def greet():                  # yeh asli function hai
    print("Hello from decorators class from chaicode")

greet()                       # jab call karenge to pehle/baad wala code bhi chalega

print(greet.__name__)         # function ka naam print karega (wraps ki wajah se 'greet' hi dikhayega)
