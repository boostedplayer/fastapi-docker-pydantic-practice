from pydantic import BaseModel,EmailStr
from typing import List,Dict

from pydantic import computed_field

# used when we dont take value from user but we compute a value using existing fields




class Patient(BaseModel):

    name : str
    email : EmailStr
    age : int
    weight : float
    married : bool
    allergies : List[str]
    contact_details : Dict[str,str]


    @computed_field
    @property
    def bmi(self) -> float: 

        #jo aap signature dete ho vhi field ka name banjata h

        bmi = round(self.weight/(self.height**2),2)
        return bmi
    
def update_patient_data(patient : Patient):

    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.allergies)
    print(patient.bmi) #we can get it from here
    print(patient.contact_details)
    print('inserted into db')