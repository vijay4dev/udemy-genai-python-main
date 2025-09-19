# from typing import List, Optional
# from pydantic import BaseModel


# class Address(BaseModel):
#     street: str
#     city: str
#     postal_code: str

# class User(BaseModel):
#     id: int
#     name: str
#     address: Address


# address = Address(
#     street="123 something",
#     city="Jaipur",
#     postal_code="100001"
# )

# user = User(
#     id=1,
#     name="Hitesh",
#     address=address,
# )


# user_data = {
#     "id": 1,
#     "name": "Hitesh",
#     "address": {
#         "street": "321 something",
#         "city": "Paris",
#         "postal_code": "20002"
#     }
# }

# user = User(**user_data)
# print(user)

from typing import List , Optional
from pydantic import BaseModel

class address(BaseModel):
    street:str
    city:str
    postal_code:str
    

class User(BaseModel):
    id:int
    name:str
    address:address
    
    
try:
    data = {
        "id":12.33,
        "name":"vijay",
        "address":{
            "street":"28 a",
            "city":"jdp",
            "postal_code":"342001"
        }
    }
    
    U = User(**data)
    print(U)
    
    
except ValueError as e:
    print(e)