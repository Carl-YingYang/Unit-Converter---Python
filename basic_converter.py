# logical code

# Function to convert Kilometers to Miles
# Formula: Miles = Km * 0.621371
def km_to_miles(km):
    return km * 0.621371

# Function to convert Celsius to Fahrenheit
# Formula: (C * 9/5) + 32


def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32


print('------------------------------')
km_value = float(input("Enter distance in kilometers: "))
celcius_value = float(input("Enter temperature in Celsius: "))

# Test it strictly in the console first to be sure
print('------------------------------')
print("Conversion Results:")
print('------------------------------')
print(f'{km_value} km is {km_to_miles(km_value)} miles')
print(f'{celcius_value} C is {celsius_to_fahrenheit(celcius_value)} F')
