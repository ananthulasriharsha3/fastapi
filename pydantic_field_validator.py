from pydantic import BaseModel,EmailStr,Field,field_validator
from typing import List,Dict

class validator(BaseModel):
    name:str
    age:int
    email:EmailStr
    weight:float
    allergers:List[str]
    contact_Details:Dict[str,int]

    @field_validator("name" , mode="after")
    @classmethod
    def Transform(cls,value):
        return value.upper()

    @field_validator("email")
    @classmethod
    def email_validator(cls,value):
        valid_email=["infosys.com","tcs.com"]
        validatorr= value.split("@")[-1]
        if validatorr not in valid_email:
            raise ValueError("Your domain is wrong")
        return value


Paintent={"name":"siddu","age":20,"email":"sriharsha@infosys.com","weight":12.0,"allergers":["none"],"contact_Details":{"phone No":7306396541}}
p1=validator(**Paintent)
def insert_into_db(paintent:validator):
    print(paintent.name)

insert_into_db(paintent=p1)







from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated
class Validation(BaseModel):
    name:str=Field(max_length=50)
    age:Annotated[str,Field(gt=0,lt=120,title="Email",description="Enter Youe Email")]
    email:EmailStr
    rating:float=Field(gt=0,lt=5.0)
    movies:List[str]
    records:Annotated[Dict[str,str] , Field(title="add your ")]
    linkedin_url:AnyUrl

def insert_into_db(form):
    # print(form.name)
    # print(form.age)
    print("inserted into db")
    # print(form.model_dump()) # in normal way
    print(form.model_dump_json())

def updated_into_db(form):
    print(form.name)
    print(form.age)
    print("updated into db")

detials={"name":"Siddu",
         "age":23,
         "email":"ananthulasriharsha3@gmail.com",
         "rating":2.5,
         "movies":["single","vishnu vinyasam","om bheem bhush"], 
         "records":{"rtc":"1000cr","sudharsan":"2000cr"},
         "linkedin_url":"https://www.linkedin.com/sriharsha-ananthula"
         }
form=Validation(**detials)
insert_into_db(form)