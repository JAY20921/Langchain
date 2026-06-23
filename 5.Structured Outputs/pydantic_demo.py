from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class person(BaseModel):
    name : str = 'jzz'
    age : Optional[int] = None
    email : EmailStr
    cgpa : float = Field(gt=0.0, lt=10.0, description='A decimal value representing the cgpa of student')


person = person(name="123", age="23",email="EMAIL_ADDRESS@dgs.hj", cgpa=9.9)
print(dict(person))
print(person.model_dump_json())