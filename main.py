class Taxopark:
    def __init__(self, driver_name, car_model):
        self.driver_name = driver_name
        self.car_model = car_model
        self.is_busy = False

class TaxiService:
    def __init__(self):
        self.drivers = []
        self.cars = []

    def add_driver(self, name, car):
        self.drivers.append(Taxopark(name, car))
        print(f"Driver {name} added.")

    def add_car(self, driver_name, car_model):
        self.cars.append(Taxopark(driver_name, car_model))
        print(f"Car {car_model} for {driver_name} added.")

    def get_free_drivers(self):
        return [d for d in self.drivers if not d.is_busy]

    def get_busy_drivers(self):
        return [d for d in self.drivers if d.is_busy]

    def get_free_cars(self):
        return [c for c in self.cars if not c.is_busy]

    def get_busy_cars(self):
        return [c for c in self.cars if c.is_busy]

    def order_taxi(self, driver_name):
        driver = None
        car = None
        for d in self.drivers:
            if d.driver_name == driver_name and not d.is_busy:
                driver = d
                break
        if not driver:
            print(f"Driver '{driver_name}' not available.")
            return
        for c in self.cars:
            if c.driver_name == driver_name and not c.is_busy:
                car = c
                break
        if not car:
            print(f"Car for '{driver_name}' not available.")
            return
        driver.is_busy = True
        car.is_busy = True
        print(f"Taxi ordered: {driver_name} ({car.car_model})")

    def release_taxi(self, driver_name):
        for d in self.drivers:
            if d.driver_name == driver_name:
                d.is_busy = False
        for c in self.cars:
            if c.driver_name == driver_name:
                c.is_busy = False
        print(f"Taxi '{driver_name}' is now free.")


taxi_service = TaxiService()

taxi_service.drivers.append(Taxopark("Ali", "Toyota"))
taxi_service.drivers.append(Taxopark("Vali", "Honda"))

taxi_service.cars.append(Taxopark("Ali", "Toyota"))
taxi_service.cars.append(Taxopark("Vali", "Honda"))
taxi_service.cars.append(Taxopark("Hasan", "BMW"))


def menu():
    while True:
        print("\n=== TAXI SERVICE ===")
        print("1. Show free drivers")
        print("2. Show busy drivers")
        print("3. Show free cars")
        print("4. Show busy cars")
        print("5. Order taxi")
        print("6. Release taxi")
        print("7. Add driver")
        print("8. Add car")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            free = taxi_service.get_free_drivers()
            print([d.driver_name for d in free])

        elif choice == "2":
            busy = taxi_service.get_busy_drivers()
            print([d.driver_name for d in busy])

        elif choice == "3":
            free = taxi_service.get_free_cars()
            print([f"{c.driver_name} - {c.car_model}" for c in free])

        elif choice == "4":
            busy = taxi_service.get_busy_cars()
            print([f"{c.driver_name} - {c.car_model}" for c in busy])

        elif choice == "5":
            name = input("Enter driver name: ")
            taxi_service.order_taxi(name)

        elif choice == "6":
            name = input("Enter driver name: ")
            taxi_service.release_taxi(name)

        elif choice == "7":
            name = input("Driver name: ")
            car = input("Driver car model: ")
            taxi_service.add_driver(name, car)

        elif choice == "8":
            name = input("Driver name: ")
            car = input("Car model: ")
            taxi_service.add_car(name, car)

        elif choice == "0":
            break

        else:
            print("Invalid option.")


menu()
