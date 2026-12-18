
from pydantic import BaseModel,field_validator

class Customer(BaseModel):
    id:int
    first_name:str
    last_name:str
    email:str
    gender:str
    ip_address:str

    @field_validator('email')
    def validate_email(cls,v):
        if '@' not in v:
            raise ValueError('email !!!')
        return v
    
def main():
    c = Customer(id=1,first_name="Robert",last_name="MUG",email="toto",ip_address="127.0.0.1",gender="H")
    print(c)
if __name__ == '__main__':
    main()