# if in pydantic aap kisii ek model ko kisi or model mai as a field use krne lgo toh
# then we called it nested model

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

# address : 'house no32, sec 65, faridabad, haryana, 121003'
# as it is a complex field we have to build another model for address

address_dict = {
    'city' : 'faridabad', 'state':'haryana', 'pin' : '121003'
}
address = Address(**address_dict)


patient_dict = {
    'name':'sarthak', 'gender':'male', 'age' : 20, 'address' : address 
}
patient = Patient(**patient_dict)


#address will be object of address class

print(patient.name)
print(patient.address.city)
print(patient.address.name)