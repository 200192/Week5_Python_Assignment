# this is a smartphone class
class Smartphone:
  def __init__(self, brand, model, battery):
      self.brand = brand
      self.model = model
      self.batt = battery   

  def show_info(self):
      print("Brand is:",self.brand)
      print("Model is:",self.model)
      print()  

  def check_batt(self):
      print("Battery left:", self.batt,"hours")

  def charge(self):
      print("Charging the phone...")
      self.batt = 100
      print("Phone charged!!!")
      print()

# this is a gaming phone class
class GamingPhone(Smartphone):
  def __init__(self, brand, model, batt, cooling):
      self.brand = brand
      self.model = model
      self.batt = batt
      self.cooling = cooling   

  def show_info(self):
      if self.cooling == True:
          print(self.brand, self.model, "has cooling system")
      else:
          print(self.brand, self.model, "no cooling system")
      print()  

  def play_game(self,hours):
      if hours>5:
          print("Too much gaming!")
      else:
          print("Playing game for",hours,"hours")
      print("Have fun!")   

# create phones
p1 = Smartphone("Apple","iPhone 14",24)
p2 = GamingPhone("Samsung","S23 Ultra",20,True)

# use phones
print("=== Phone 1 ===")
p1.show_info()
p1.check_batt()
p1.charge()
p1.check_batt()

print("=== Phone 2 ===")
p2.show_info()
p2.check_batt()
p2.play_game(3)
p2.play_game(6)   
