# from abc import ABC,abstractmethod
# class Person(ABC):
#     def __init__(self, name, age, passport, salary):
#         self.name = name
#         self.age = age
#         self.__passport = passport
#         self.__salary = salary

#     @abstractmethod
#     def info(self):
#         pass

#     @property
#     def passport(self):
#         return self.__passport

#     @passport.setter
#     def passport(self, value):
#         self.__passport = value

#     @passport.deleter
#     def passport(self):
#         del self.__passport

#     @property
#     def salary(self):
#         return self.__salary

#     @salary.setter
#     def salary(self, value):
#         self.__salary = value

#     @salary.deleter
#     def salary(self):
#         del self.__salary


# class Employee(Person):
#     def __init__(self, name, age, passport, salary,):
#         super().__init__(name, age, passport, salary)
        

# emp1=Employee("Izzatbek",16,"AD7771212",50000,)
# print(getattr(emp1,"name"))



