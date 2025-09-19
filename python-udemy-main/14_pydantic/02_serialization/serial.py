from pydantic import BaseModel, ConfigDict
from typing import List
from datetime import datetime


class Address(BaseModel):
    street: str
    city: str
    zip_code: str


class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    createdAt: datetime
    address: Address
    tags: List[str] = []

    # More config options here 👇
    model_config = ConfigDict(
        # 1. Custom serialization (already using datetime)
        json_encoders={
            datetime: lambda v: v.strftime('%d-%m-%Y %H:%M:%S'),
            Address: lambda v: f"{v.street}, {v.city} ({v.zip_code})"
        },

        # 2. Allow extra fields (by default they raise error)
        extra="allow",

        # 3. Make the model immutable (frozen = True)
        frozen=True,

        # 4. Always validate assignment (keeps model clean)
        validate_assignment=True,

        # 5. Control whether None values are included in dumps
        ser_json_none=True,   # include None in JSON
    )


user = User(
    id=1,
    name="Hitesh",
    email="h@hitesh.ai",
    createdAt=datetime(2024, 3, 15, 14, 30,),
    address=Address(
        street="Something",
        city="Jaipur",
        zip_code="009988"
    ),
    is_active=False,
    tags=["premium", "subscriber"],
    # This extra field will be ignored unless `extra="allow"`
    random_field="This will be accepted only if extra=allow",
    random_1field="This will be accepted only if extra=allow"
)

# Normal dict
python_dict = user.model_dump()
print(user)
print("="*30)
print(python_dict)

# JSON serialization
json_str = user.model_dump_json()
print("="*30)
print(json_str)
