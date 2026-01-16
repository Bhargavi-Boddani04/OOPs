#practice using classes and objects by writing a program to create laptop object
class laptop():
    def __init__ (self,brandname,color,size,model,storage,battery):
        self.brandname = brandname
        self.color = color
        self.size = size
        self.model = model
        self.storage = storage
        self. battery = battery
    def gaming (self):
            print(f"you are gaming ludo")
    def movies (self,movie,app_name):
            print(f"you are watching movies on {app_name}movie{movie}")
    def listening (self,app,brandname):
            print(f"you are listening through {app} in the {brandname}")
    def editing (self,app,brandname):
            print(f"you are editing in{app}")
    def browsing (self,browser):
            print(f"you are browsingfrom {browser} on {self.brandname}")
acer = laptop("acer intel","grey","17","aspire3","255gb","90")
acer.gaming()
acer.movies("kantara","amazonprime")
acer.listening("youtube","acer")
acer.browsing("chrome")