from base_vehicle import BaseBraitenbergVehicle
import numpy as np

class BraitenbergVehicleConstantRotation(BaseBraitenbergVehicle):
    def __init__(self, x=0, y=0, angle=0, intensity_diff=0.2):
        super().__init__(x, y, angle)
        self.intensity_diff = intensity_diff  # Constant difference between normalized intensities
        
    def calculate_wheel_speeds(self, left_intensity, right_intensity):
        # Normalize intensities so their difference is constant
        total_intensity = left_intensity + right_intensity
        if total_intensity > 0:
            # Scale intensities to have a constant difference
            scale = self.intensity_diff / abs(left_intensity - right_intensity) if left_intensity != right_intensity else 1
            left_intensity = left_intensity * scale
            right_intensity = right_intensity * scale
        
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