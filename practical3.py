class vehicle:
    company_name="national transport service"

    def __init__(self,vehicle_id,plate_number,capacity):
        self.vehicle_id=vehicle_id
        self.plate_number=plate_number
        self.capacity=capacity
        self._status="Available"

        def start(self):
            self._status="on trip"
            print(f"vehicle{self.plate_number}started trip")
        
        def stop(self):
            self._status="Available" 
            print(f"vehicle{self.plate_number}trip completed")
        
        def get_status(self):
            return self._status
        

class Bus(vehicle):
    def __init__(self, vehicle_id, plate_number, capacity,Route_number):
        super().__init__(vehicle_id, plate_number, capacity)
        self.Route_number=Route_number
    
    def calculate_fare(self,distance):
        return distance*2.5
    
class driver:
    def __init__(self,driver_id,name,license_number):
        self.driver_id=driver_id
        self.name=name
        self.license_number=license_number
        self.assigned_vehicle=None
    def assign_vehicle(self,vehicle):
        self.assigned_vehicle=vehicle
        print(f"{self.name} assigned to {vehicle.plate_number}")


class route:
    def __init__(self,route_number,start_point,end_point,distance):
        self.route_number=route_number
        self.start_point=start_point
        self.end_point=end_point
        self.distance=distance
    
    def route_info(self):
        return f"route {self.route_number}:{self.start_point}: {self.end_point}"

class maintenance:
    @staticmethod
    def perform_service(vehicle):
        vehicle.status="under maintenance"
        print(f"{vehicle.plate_number}is under maintenance")

class minibus(Bus):
    def calculate_fare(self, distance):
        return distance*3.0
    

route1=route(101,"colombo","Kandy",115)

bus1=Bus(1,"NB-1234",54,route1.route_number)
mini_bus=minibus(2,"NB-2345",30,route1.route_number)
driver1=driver(1,"Kamal","B12345")
driver1.assign_vehicle(bus1)
bus1.start()

