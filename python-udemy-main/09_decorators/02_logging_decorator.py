from functools import wraps

def log_activity(func): #decorator function with defination that takes a funciton in parameter
    @wraps(func) # for meta data 
    def wrapper(*args, **kwargs): # the wrapper function which will return the decorator
        print(f"🚀 Calling: {func.__name__}") 
        result = func(*args, **kwargs)
        print(f"✅ Finished: {func.__name__}")
        return result
    return wrapper

@log_activity  # decorator name
def brew_chai(type, milk="no"): # function that takes string and also has default key value pair arg
    print(f"Brewing {type} chai and milk status {milk}") # prints the string

brew_chai("Masala") # pasing the string  in the funciton