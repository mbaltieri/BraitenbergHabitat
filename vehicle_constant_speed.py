from base_vehicle import BaseBraitenbergVehicle

class BraitenbergVehicleConstantSpeed(BaseBraitenbergVehicle):
    def __init__(self, x=0, y=0, angle=0, normalization_sum=1):
        super().__init__(x, y, angle)
        self.normalization_sum = normalization_sum
        
    def calculate_wheel_speeds(self, left_intensity, right_intensity):
        # Normalize intensities so their sum is normalization_sum
        total_intensity = left_intensity + right_intensity
        if total_intensity > 0:
            left_intensity = (left_intensity / total_intensity) * self.normalization_sum
            right_intensity = (right_intensity / total_intensity) * self.normalization_sum
        
        # Use base class implementation with normalized intensities
        return super().calculate_wheel_speeds(left_intensity, right_intensity)
        
    def update(self, light_source):
        left_intensity, right_intensity = self.sense_light(light_source)
        
        # Calculate wheel speeds using normalized intensities
        left_wheel, right_wheel = self.calculate_wheel_speeds(left_intensity, right_intensity)
        
        # Calculate motion parameters
        forward_speed = self.calculate_motion(left_wheel, right_wheel)
        
        # Update position and orientation
        self.update_position(forward_speed)
        
        return left_intensity, right_intensity 