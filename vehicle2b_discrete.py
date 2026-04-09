import numpy as np
from base_vehicle_discrete import BaseBraitenbergVehicleDiscrete

class BraitenbergVehicle2bDiscrete(BaseBraitenbergVehicleDiscrete):
    """A discrete-time version of Braitenberg Vehicle 2b using difference equations"""
    
    def __init__(self, x, y, angle, step_size=0.1, rotation_step=np.pi/8):
        """
        Initialize the vehicle with position and orientation
        
        Args:
            x (float): Initial x position
            y (float): Initial y position
            angle (float): Initial angle in radians
            step_size (float): Distance to move in each step
            rotation_step (float): Angle to rotate in each step (in radians)
        """
        super().__init__(x, y, angle)
        self.step_size = step_size
        self.rotation_step = rotation_step
        
        # Vehicle parameters
        self.wheel_distance = 0.2  # Distance between wheels
    
    def update(self, light_source):
        """
        Update vehicle state using difference equations
        
        Args:
            light_source (tuple): (x, y) position of the light source
            
        Returns:
            tuple: (left_light_intensity, right_light_intensity)
        """
        # Get light intensities
        left_light, right_light = self.sense_light(light_source)
        
        # Calculate wheel speeds using base class implementation
        left_wheel, right_wheel = self.calculate_wheel_speeds(left_light, right_light)
        
        # Store speeds for plotting
        self.left_wheel_speed = left_wheel
        self.right_wheel_speed = right_wheel
        self.centroid_speed = (left_wheel + right_wheel) / 2
        self.angular_speed = (right_wheel - left_wheel) / self.wheel_distance
        
        # Update position and angle using discrete steps
        self.x += self.step_size * np.cos(self.angle)
        self.y += self.step_size * np.sin(self.angle)
        self.angle += self.rotation_step * np.sign(self.angular_speed)
        
        return left_light, right_light 