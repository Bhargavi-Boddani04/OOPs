#Encpasulation
print("*******************************Encapsulation*************************")
print("***************************Public***********************************")
class gfather():
    def __init__(self,a):
        self.a=a
        print(f"This is Base class {a}")
        obj=gfather("100 Cr")


class father(gfather):
   def display(self):
     print(f"This is derived class {self.a}")
     obj=father("100 Cr")
     obj.display()

     print("****************************protected*********************")
class gfather1():
   def __init__(self,b):
      self._b=b
      print(f"This is  Base class {b}")

class father1(gfather1):
   def display(self):
      print(f"This is derived class {self._b}")
      obj1 = father1("50 Cr")
      obj1.display()

print("***************************Private data*******************************")
class gfather2():
   def __init__(self,c):
      self.__c=c
      print(f"This is Base class {c}")

class father2(gfather2):
  def display(self):
     print(f"This is derived class {self.__c}")
obj2=gfather2("20 Cr")
#obj2.display()

print("*************************Data abstraction************************")
from abc import ABC,abstractmethod
class abstract_demo(ABC):
   @abstractmethod
   def display3(self):
      pass
   @abstractmethod
   def display4(self):
      pass

class demo(abstract_demo):
   def display3(self):
      print(f"Implementation derived class")
   def display4(self):
      print(f"Implementation 2 is done")
obj3=demo()
obj3.display3()
obj3.display4()
  

print("**********************Payment Program**********************")
from abc import ABC,abstractmethod
class payment(ABC):
   @abstractmethod
   def pay(self):
      pass

class gpay(payment):
   def pay(self):
      print(f"payment done via gpay")
class phonepe(payment):
   def pay(self):
      print(f"payment done via phone Phonepe")


class cred(payment):
   def pay(self):
      print(f"payment done via cred")
obja= gpay()
obja.pay()
objb=phonepe()
objb.pay()
objc=cred()
objc.pay()