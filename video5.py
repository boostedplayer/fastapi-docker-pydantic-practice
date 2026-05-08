from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
# Annotated is added to add description
# Literal is used to to have choices like male female
import json


app = FastAPI()

def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
        return data
    
def save_data(data):
    with open('patients.json','w') as f:
        json.dump(data,f)
    
class Patients(BaseModel):

    id : Annotated[str,Field(...,description="id of the patient", examples=['p1'])]
    name : Annotated[str,Field(...,description="name of the patient")]
    city : Annotated[str,Field(...,description="name of the city where patient is living")]
    age : Annotated[int,Field(...,description="age of patient",gt=0,lt=120,strict=True)]
    gender : Annotated[Literal['male','female','others'],Field(...,description="sex of the patient",strict=True)]
    height : Annotated[float,Field(...,gt=0,description="height of the patient in meters")]
    weight : Annotated[float,Field(...,gt=0,description="weight of the patient in kg")]

    @computed_field
    @property
    def bmi(self)->float:

        bmi = round(self.weight/(self.height**2),2)
        return bmi
    @computed_field
    @property
    def verdict(self)->str:

        if self.bmi < 18.5 :
            return "underweight"
        if self.bmi < 25:
            return "normal"
        if self.bmi < 30:
            return "overweight"
        else:
            return "obese"
        
class PatientUpdate(BaseModel):

    name : Annotated[Optional[str],Field(default=None)]
    city : Annotated[Optional[str],Field(default=None)]
    age : Annotated[Optional[int],Field(default=None,strict=True)]
    gender : Annotated[Optional[Literal['male','female']],Field(default=None)]
    height : Annotated[Optional[float],Field(default=None,gt=0)]
    weight : Annotated[Optional[float],Field(default=None,gt=0)]



        

@app.post('/create')
def create_patient(patient: Patients): #Pydantic object h

    #request body se data aara h voh fastapi directly pydantic ko bhejderha hai, hame data khud se recieve nhi krna padrha, pydantic apne aap then validate kr rha h

    #fastapi recieves data automatically and wtv data will this function will get that will be already validated

    #behind the scenes bmi bhee calculate hojayega and verdict bhee

    #loading existing data
    data = load_data()

    #check if the patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400,detail="patient already exists")
    
    #add the patient to the db
    data[patient.id] = patient.model_dump(exclude=['id']) #pydantic object to python list

    #save into the json file
    save_data(data)

    return JSONResponse(status_code=201,content={'message':"patient created successfully"})  #json res mai status and content bhejte ho



@app.put('edit/{patient_id}')
def update_patient(patient_id : str, patient_update : PatientUpdate ):

    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404,detail="patient not found")
    
    existing_data = data[patient_id]
    updated_patient_info = patient_update.model_dump(exclude_unset=True)
    for key,value in updated_patient_info.items():
        existing_data[key] = value 

    # data[patient_id] = existing_data
    # but here is the tricky part, suppose we changed the weight because of which bmi and verdict is also changed so we have handle that part dynamically

    #    existing_data -> Pydantic object patient

    # aesa krne se kya faida hoga new values ke sath ek new pydantic object banega then use process mai new computed field calculate hojayengi

    existing_data['id'] = patient_id
    patient = Patients(**existing_data)
    existing_data = patient.model_dump(exclude='id')

    data[patient_id] = existing_data

    save_data(data)

    return JSONResponse(status_code=202, content={"message":"patient updated"})


@app.delete('/delete/{patient_id}')
def delete_patient(patient_id : str):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404,detail="patient not found")
    
    del data[patient_id]

    save_data(data)

    return JSONResponse(status_code=200,content={"message":"patient deleted"})