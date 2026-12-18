# 3. Custom Validators

from pydantic import BaseModel, field_validator

class User(BaseModel):
    name: str
    age: int

    @field_validator("age")
    def age_check(cls, value):
        if value < 18:
            raise ValueError("Age must be at least 18")
        return value
    
user = User(name="Bob",age=17)
print(user) # raises error "Age must be at least 18"


# @field_validator("age") tells Pydantic to call that function automatically when it validates age during User(...)
