# class Person:
#     def person(a,b):
#         return a*b

# class Constructor:
#     def __init__(self, a, b):
#         self.a=a
#         self.b=b

# class Test:
#     def test(self):
         
        
        
        
# class Math:
#     @staticmethod
#     def math(a,b: int):
#         print(a*b)
# Math.math(10,5)

# class Connector:
#     @staticmethod
#     def connector(a,b: str):
#         print(a+b)
# Connector.connector("abc", "def")
        
        

# # Single inheritance 

# class A:
#     pass

# class B(A):
#     pass

# # Multiple inheritance

# class A:
#     pass

# class B:
#     pass

# class C(A, B):
#     pass

# # Multilevel inheritance

# class A:
#     pass

# class B(A):
#     pass

# class C(B):
#     pass

# # Hierarchic inheritance

# class A:
#     pass

# class B(A):
#     pass

# class C(A):
#     pass

# # Hybrid inheritance

# class A:
#     pass

# class B(A):
#     pass

# class C(A):
#     pass


# class B(A):
#     pass

# class C(B):
#     pass
    
    
# class Animal:
#     def sound(self):
#         pass
# class Dog(Animal):
#     def dog(self):
#         print("Dog barks")
# class Cat(Animal):
#     def cat(self):
#         print("Cat meows")

# animals = Dog()
# animals.dog()
# animals = Cat()
# animals.cat()

# taksopark. bo'sh/band hodimlarni ko'rish. bo'sh/band mashinalarni ko'rish. band qilgan mashina bilan hodimlar soni bir xil bo'lishi kerak

class Taxopark:
    def __init__(self, driver_name, car_model):
        self.driver_name = driver_name
        self.car_model = car_model
        self.is_busy = False
        
class TaxiService:
    def __init__(self):
        self.drivers = []
        self.cars = []
        
class Clients:
    def __init__(self):
        self.clients = []

taxi_service = TaxiService()
taxi_service.drivers.append(Taxopark("Ali", "Toyota"))
taxi_service.drivers.append(Taxopark("Vali", "Honda"))
taxi_service.cars.append(Taxopark("Ali", "Toyota"))
taxi_service.cars.append(Taxopark("Vali", "Honda"))
taxi_service.cars.append(Taxopark("Hasan", "BMW"))
