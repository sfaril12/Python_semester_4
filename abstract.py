from abc import ABC, abstractmethod
 
class animal(ABC):
     
     @abstractmethod
     def move(self):
         pass
     
class human(animal):
    def move(self):
        print ("I can walk and run")
class snake(animal):
    def move(self):
        print ("I can crawl")
class dog(animal):
    def move(self):
        print ("I can bark")
class lion(animal):
    def move(self):
        print ("I can walk and roar")
        
#driver code

R = human()
R.move()

K = snake()
K.move()

R = dog()
R.move()

K = lion()
K.move()

#L = animal()
#L.move()

"safaril","E1E124049",70,80,78
