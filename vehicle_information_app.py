# Tay-Asia Franklin
# SDEV 220
# Vehicle Information App
# Date: 11/15/2025

# Vehicle super class
class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type

# Automobile subclass
class Automobile(Vehicle):
    def __init__(self, year, make, model, doors, roof):
        super().__init__("car")  # Vehicle type is automatically "car"
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof

# Function to get validated input for doors
def get_doors():
    while True:
        doors = input("Enter the number of doors (2 or 4): ").strip()
        if doors in ["2", "4"]:
            return doors
        else:
            print("Invalid input. Please enter 2 or 4.")

# Function to get validated input for roof
def get_roof():
    while True:
        roof = input("Enter the type of roof (solid or sun roof): ").strip().lower()
        if roof in ["solid", "sun roof"]:
            return roof
        else:
            print("Invalid input. Please enter 'solid' or 'sun roof'.")

# Main program
def main():
    print("Welcome to the Vehicle Information App!\n")
    year = input("Enter the year of the car: ").strip()
    make = input("Enter the make of the car: ").strip()
    model = input("Enter the model of the car: ").strip()
    doors = get_doors()
    roof = get_roof()

    # Create an Automobile object
    my_car = Automobile(year, make, model, doors, roof)

    # Display the vehicle information
    print("\nVehicle Information:")
    print(f"Vehicle type: {my_car.vehicle_type}")
    print(f"Year: {my_car.year}")
    print(f"Make: {my_car.make}")
    print(f"Model: {my_car.model}")
    print(f"Number of doors: {my_car.doors}")
    print(f"Type of roof: {my_car.roof}")

# Run the program
if __name__ == "__main__":
    main()