from pydantic import BaseModel

class Product(BaseModel):
    
    id: int
    name:str
    price:float
    in_stock:bool = True 
    

pro1 = Product(id=1,name="chai" , price=99.1 , in_stock=False)

pro2 = Product(id=2,name="dhiwise" , price=29.1)

# pro3 = Product(name="dhiwise" , price=29.1) it will throw an error

print(pro2)
