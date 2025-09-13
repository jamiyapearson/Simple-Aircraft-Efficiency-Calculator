#made by Jamiya Pearson
#bus204 intro to business programming
#this code will collect users aircraft inputs and then calculate flight efficiency

#meaningful variables

aircraft_manufacturer = "" #creates a variable to store aircraft manufacturer name and initializes it as a string

aircraft_model_year = "" #creates a variable to store the model year and initializes it as a string

aircraft_model_name = "" #creates a variable to store model name of aircraft and initializes it as a string

number_of_hours_flown = 0.0 #creates a variable to store the number of hours flown and initializes it as a float

amount_of_fuel_used = 0.0 #creates a variable to store the amount of fuel used and initializes it as a float



#input collection

aircraft_manufacturer = input(" what is your aircraft's manufacturer? :") #collects the name of aircrafts manufactuter

aircraft_model_year = input(" what is the model year of your aircraft? :") #collects the model year of the aircraft

aircraft_model_name = input (" what is the model name? :") #collects the model name

number_of_hours_flown = float(input("number of hours flown? :")) #collect the number of hours the aircraft had flown

amount_of_fuel_used = float(input("amount of fuel used? :")) #collects the about of fuel used by aircraft (in gallons)

flight_efficiency = number_of_hours_flown/amount_of_fuel_used #caluculates the flight's efficiency buy dividing hour flown by amount of fuel used

print() #empty line for space

print ("Manufactuer:",aircraft_manufacturer,"Model Year:",aircraft_model_year,"Model Name:",aircraft_model_name) #displays aircrafts manufacuturer, model year, model year

print ("Flight efficiency:" ,(flight_efficiency)) #displays calculated flight efficiency

