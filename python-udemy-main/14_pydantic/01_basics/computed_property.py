# from pydantic import BaseModel, computed_field, Field


# class Product(BaseModel):
#     price: float
#     quantity: int

#     @computed_field
#     @property
#     def total_price(self) -> float:
#         return self.price * self.quantity
    

# class Booking(BaseModel):
#     user_id: int
#     room_id: int
#     nights: int = Field(..., ge=1)
#     rate_per_night: float

#     @computed_field
#     @property
#     def total_amount(self) -> float:
#         return self.nights * self.rate_per_night
    
# booking = Booking(
#     user_id=123,
#     room_id=456,
#     nights=3,
#     rate_per_night=100.0
# )

# print(booking.total_amount)
# print(booking.model_dump())



from pydantic import BaseModel, computed_field , Field


class User(BaseModel):
    name:str
    lastname:str
    
    @computed_field
    @property
    def join_name(self) -> str:
        return f"the full name is {self.name} {self.lastname}"
    
try:
    U = User(name="vijay" , lastname="banjara")
    print(U.join_name)
except ValueError as e:
    print(e)