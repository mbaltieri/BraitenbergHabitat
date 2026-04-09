from base_vehicle import BaseBraitenbergVehicle
import numpy as np

class BraitenbergVehicleConstantSpeedRotation(BaseBraitenbergVehicle):
    def __init__(self, x=0, y=0, angle=0, normalization_sum=1, intensity_diff=.01):
        super().__init__(x, y, angle)
        self.sensor_offset = 0.2  # Distance of sensors from center
        self.normalization_sum = normalization_sum  # For constant linear speed
        self.intensity_diff = intensity_diff  # For constant rotation speed
        
    def calculate_wheel_speeds(self, left_intensity, right_intensity):
        # Set both sum and difference to constants
        # left_intensity + right_intensity = normalization_sum
        # left_intensity - right_intensity = intensity_diff
        if left_intensity > right_intensity:
            left_intensity = (self.normalization_sum + self.intensity_diff) / 2
            right_intensity = (self.normalization_sum - self.intensity_diff) / 2
        elif left_intensity < right_intensity:
            left_intensity = (self.normalization_sum - self.intensity_diff) / 2
            right_intensity = (self.normalization_sum + self.intensity_diff) / 2
        
        # Use base class implementation with constant intensities
        return super().calculate_wheel_speeds(left_intensity, right_intensity)
        
    def update(self, light_source):
        left_intensity, right_intensity = self.sense_light(light_source)
        
        # Calculate wheel speeds using constant intensities
        left_wheel, right_wheel = self.calculate_wheel_speeds(left_intensity, right_intensity)
        
        # Calculate motion parameters
        forward_speed = self.calculate_motion(left_wheel, right_wheel)
        
        # Update position and orientation
        self.update_position(forward_speed)
        
        return left_intensity, right_intensity 