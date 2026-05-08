from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal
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


