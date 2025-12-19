print("This is Temperature Conversion Program")
print("1. Celsius to Fahrenheit and Kelvin")
print("2. Fahrenheit to Celsius and Kelvin")
print("3. Kelvin to Celsius and Fahrenheit")

user_choice = int(input("Enter your choice (1-3): "))

if user_choice == 1:
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15

    print("Fahrenheit:", round(fahrenheit, 2))
    print("Kelvin:", round(kelvin, 2))

elif user_choice == 2:
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    kelvin = celsius + 273.15

    print("Celsius:", round(celsius, 2))
    print("Kelvin:", round(kelvin, 2))

elif user_choice == 3:
    kelvin = float(input("Enter temperature in Kelvin: "))
    celsius = kelvin - 273.15
    fahrenheit = (celsius * 9/5) + 32

    print("celsius:",round(celsius,2)) 
    print("Fahrenheit:", round(fahrenheit, 2))

else:
    print("Invalid choice!,please enter choice between 1 to 3")

