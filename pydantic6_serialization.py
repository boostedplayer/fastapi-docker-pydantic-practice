# how we can import are python object as python dict or json

from pydantic import BaseModel


class Address(BaseModel):

    city : str
    state : str
    pin : str


class Patient(BaseModel):

    name : str
    gender : str 
    age : int
    address : Address


address_dict = {
    'city' : 'faridabad', 'state':'haryana', 'pin' : '121003'
}
address = Address(**address_dict)


patient_dict = {
    'name':'sarthak', 'gender':'male', 'age' : 20, 'address' : address 
}
patient = Patient(**patient_dict)


patient.model_dump() #include all

patient.model_dump(include = ['name','gender']) #will include these 2
patient.model_dump(exclude = ['name','gender']) #will exclude these 2
patient.model_dump(exclude = {'address':['state']}) #will exclude this
patient.model_dump(exclude_unset = True) #fields with default values will not be included 


#pydantic model object ko python dict banadega
patient.model_dump_json()
#pydantic model object ko json banadega