from pydantic import BaseModel,EmailStr
from typing import List,Dict

from pydantic import model_validator



class Patient(BaseModel):

    name : str
    email : EmailStr
    age : int
    weight : float
    married : bool
    allergies : List[str]
    contact_details : Dict[str,str]

    @model_validator(mode='after') #idr kisi field ke upar nhi krte poore model ke upar krte hain
    def validate_emergency_contact(cls,model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model
    # give error if there no emergency key found in contact details


def update_patient_data(patient : Patient):

    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.allergies)
    print(patient.contact_details)
    print('inserted into db')


patient_info = {
    'name':'xyz',
     "":"..." ,
     "contact_details" : {'phone':'52526','emergency':'892357983'}

    # if patient will not give emergency input when age is above 60, pydantic will give error. 
}