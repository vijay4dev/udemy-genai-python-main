# from pydantic import BaseModel, field_validator, model_validator


# class User(BaseModel):
#     username: str

#     @field_validator('username')
#     def username_length(cls, v):
#         if len(v) < 4:
#             raise ValueError("Username must be at least 4 characters")
#         return v
    

# class SignupData(BaseModel):
#     password: str
#     confirm_password: str

#     @model_validator(mode='after')
#     def password_match(cls, values):
#         if values.password != values.confirm_password:
#             raise ValueError("Password do not match")
#         return values



from pydantic import BaseModel , field_validator , model_validator
from typing import Any

class Usser(BaseModel):
    username:str
    name:str
    @field_validator('username')
    def username_length(cls , v):
        if len(v) < 4:
            raise ValueError("Username must be 8 charector")
        return v

class signup(BaseModel):
    password:str
    confirf_password:str
    
    @field_validator('password')
    def username_length(cls , v:Any)->Any:
        if len(v) < 4:
            raise ValueError("password must be 8 charector")
        return v
    
    @model_validator(mode='before')
    def pass_match(cls, values):
        if values.get('password') != values.get('confirf_password'):
            raise ValueError("!!!! password not match")
        return values
    
try:
    data = {
        'password':"vijay", 
        'confirf_password':"vijay"
    }
    
    U = signup(**data)
    print(U)
except ValueError as e:
    print(e)