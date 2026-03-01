class vehicle :
    def _init_(self,max_speed,mileage):
        self.max_speed=max_speed
        self.mileage=mileage
modelX = vehicle(280,18)
print("model max_speed:",modelX.max_speed)
print("model mileage:",modelX.mileage)