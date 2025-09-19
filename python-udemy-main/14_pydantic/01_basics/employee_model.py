from typing import Optional
from pydantic import BaseModel, Field
import re

class Employee(BaseModel):
    id: int
    name: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="Employee Name",
        examples="Hitesh Choudhary"
    )
    department: Optional[str] = 'General'
    salary: float = Field(
        ...,
        ge=10000
    )


class User(BaseModel):
    email: str = Field(...,
                       pattern=r'^\w+@[a-zA-Z_]+?\.[a-zA-Z]{2,3}$')
    phone: str = Field(..., 
                       pattern=r'^((\+91)?|91)?[789][0-9]{9}')
    age: int = Field(
        ...,
        ge=0,
        le=150,
        description="Age in years",
    )
    discount: float = Field(
        ...,
        ge=0,
        le=100,
        description="Discount percentage",
        title="human readable"
    )

try:
    U = User(email="toom@gmail.com" , phone='+917000000000',age=30 , discount=20.3 )
    print(U)
except ValueError as e:
    print(e)