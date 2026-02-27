from pydantic import BaseModel,Field,AnyUrl,EmailStr
from typing import List,Dict,Any,Optional,Annotated
class validation(BaseModel):
    name:Annotated[str,Field(description="enter your name",max_length=50)]
    age:Annotated[int,Field(gt=0,lt=120,title="Age of the student",description="Age should be in the range of 0-100")]
    linked_url:AnyUrl
    email:EmailStr
    married:bool=Field(default=False)
    weight:Annotated[float,Field(gt=0,strict=True)]
    allergers: List[str]=None
    contact_details:Dict[str,Any]
def insert_into_db(paitent:validation):
    print(paitent.model_dump().values())
    print(paitent.age)
    print("insterted")

details={'name':"Siddu","age":23,"married":False,"weight":22.2,"allergers":["no","sdfjsdkj"],"contact_details":{"phone_no":7306396541},"linked_url":"https://www.linked.com/in/sriharsha-ananthula"
         ,"email":"ananthulasriharsha3@gmail.com"}
d1=validation(**details)
insert_into_db(paitent=d1) 