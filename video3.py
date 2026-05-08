from fastapi import FastAPI, Path, HTTPException, Query
app = FastAPI()

import json

def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
    return data

@app.get('/')
def home():
    return {'Message' : " A Patient Management System API"}

@app.get('/about')
def about():
    return{"Message" : "its an api which is managing patients data "}

@app.get('/view')
def view():
    data = load_data()
    return data

@app.get('/patient/{id}')  
def view_patient(id:str = Path(..., description='id of the patient in the db', example='p1') ):
    data = load_data()

    if id in data:
        return data[id]
    else:
        raise HTTPException(status_code=404 , detail = 'Patient not found')
    
@app.get('/sort')
def sort_patient(sort_by : str = Query(..., description = "sort on the basis of height, weight or bmi" ,example = "/sort?sort_by=height&sort_order"), order : str = Query('asc',description="sort in asc or desc order")):
    valid_fields = ['height','weight','bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f'invalid field select from {valid_fields}')
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400, detail = " Invalid order select between asc and desc")
    
    data  = load_data()
    sort_order = True if order == 'desc' else False
    sorted_data = sorted(data.values(), key = lambda x : x.get(sort_by,0), reverse=sort_order)

    return sorted_data

