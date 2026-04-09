from base_vehicle import BaseBraitenbergVehicle

class BraitenbergVehicle2b(BaseBraitenbergVehicle):
    def __init__(self, x=0, y=0, angle=0):
        super().__init__(x, y, angle)
        
    def update(self, light_source):
        left_intensity, right_intensity = self.sense_light(light_source)
        
        # Calculate wheel speeds using base class implementation
        left_wheel, right_wheel = self.calculate_wheel_speeds(left_intensity, right_intensity)
        
        # Calculate motion parameters
        forward_speed = self.calculate_motion(left_wheel, right_wheel)
        
        # Update position and orientation
        self.update_position(forward_speed)
        
        return left_intensity, right_intensity 