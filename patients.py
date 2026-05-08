# solves 2 problems
 # - type validation
 # - data validation

    #signature
def insert_patient_data(name,age):

    print(name)
    print(age)
    print('inserted into the database')


# we were expecting the age should be int.
# but this code gonna work and database mai yehi value add hojayengi.
insert_patient_data("sarthak","forty")

# so we need something that makes input follow strict schema (the input of your wish).


    #signature          #type hinting
def insert_patient_data(name: str,age : int):

    print(name)
    print(age)
    print('inserted into the database')

# will still add this to database
# as type hinting dosent give error if input is of wrong type
insert_patient_data("sarthak","forty")



def insert_patient_data(name,age):

    if type(name) == str and type(age) == int: # not scalable  
        print(name)
        print(age)
        print('inserted into the database')
    else:
        raise TypeError("incoorect data type")

# this will give error
insert_patient_data("sarthak","forty")