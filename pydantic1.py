from pydantic import BaseModel,EmailStr,AnyUrl,Field
#pydantic khud se bohot saare data validation class provide krta h
# if hame koi custom validation add krni h, toh we use FIELD
from typing import List, Dict, Optional, Annotated
#Annotated add context-specific metadata to a type.
#provides support for type hints, enabling optional static type checking in a dynamically typed language. 
# It helps catch errors early, improves code readability, and enhances IDE support without runtime overhead.

class Patient(BaseModel):

    #isme voh voh features rhete hain jinko hame validate krna h
    # name : str = Field(max_length = 50)

    #to avoid type coercion, we use strict 

    name : Annotated[str,Field(max_length = 50,title = 'name of the patient',description ='Give the name of the patient in less than 50 chars', examples = ['sarthak bhardwaj'])]
    email : EmailStr
    linkedin_url : AnyUrl
    age : int = Field(ft=0,lt=120)
    weight : Annotated[float,Field(description ='weight of the patient',gt=0, strict = True)]#constraint no one can put wt less then 0
    married : Annotated[Optional[bool],Field(default = None, description = 'Is the patient married or not', examples = ['True','False'])]
    allergies : Annotated[Optional[List[str]],Field(default = None,max_length =5)]
    contact_details : Dict[str,str]

    #ham uske andar bhee validate krskte h
    #when ever we do it optional we have to give one default value

#here we are getting patient object of type patient
def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print('inserted')

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print('inserted')

patient_info = {'name':'nitish','email':'22spamtrash1022@gmail.com','age':30,'weight':65.7,'married':True,'allergies':['pollen','dust'],'contact_details':{'email':'abc@gmail.com','phone':'2353462'}}
# to unpack we use ** as it is dictionary
patient1 = Patient(**patient_info)

insert_patient_data(patient1)
# - scalable hogya, type validation hogyi, data validation hogyi , metadata bhee provide hogya