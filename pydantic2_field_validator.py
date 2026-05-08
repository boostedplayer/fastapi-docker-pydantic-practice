from pydantic import BaseModel, EmailStr, AnyUrl, Field

from pydantic import field_validator

# field validator is used when we have to do data validation apne hisab se
# using this we can do kisi bhee tarah ka validation
# we can also perform transformation

from typing import List,Dict,Optional,Annotated


# FIELD VALIDATOR IS ONLY PERFORMED ON SINGLE FIELD

# field validator performs in 2 mode
# before mode and after mode

class Patient(BaseModel):

    name : str
    email : EmailStr
    age : int
    weight : float
    married : bool
    allergies : List[str]
    contact_details : Dict[str,str]

    @field_validator('email') #name of the field on which we are working
    @classmethod
    def email_validator(cls,value): #cls is class ka instance
        # this instance helps ki if aapke pass koi or bhee method h
        # then you can use it here.

        valid_domains = ['hdfc.com','icici.com']
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls,value):
        return value.upper()
    
    # default value of mode is after.

    @field_validator('age', mode = 'before')
    @classmethod
    def validate_age(cls,value):

        if 0 < value < 120:
            return value
        else:
            raise ValueError('age should be in between 0 and 100')
    
    # this will give error if we gave age in string as its before type coercion
    # pydantic will pass string only in this function and thats not comparable
    # in case of after it dosent give any error as pydantic will see that there is 
    # float in a str so its gonna pass float only (type coercion)

def update_patient(patient: Patient):

    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print("inserted into the db")

patient_info = {
    'name':'sarthak',
    'email':'email@hdfc.com'
}

patient = Patient(**patient_info) 
# at this step only validation is performed
# type coercion perfoms in this step only

# if we have set mode after in field validator
# that means that value you are getting after type coercion

# if we have set mode before in field validator
# that means that value you are getting is before type coercion

update_patient(patient)