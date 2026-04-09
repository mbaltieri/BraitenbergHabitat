import numpy as np

class BaseBraitenbergVehicleDiscrete:
    def __init__(self, x=0, y=0, angle=0):
        self.x = x
        self.y = y
        self.angle = angle
        self.sensor_offset = 0.2  # Distance of sensors from center
        self.speed = 0.2
        self.left_wheel_speed = 0
        self.right_wheel_speed = 0
        self.centroid_speed = 0
        self.angular_speed = 0
        
    def get_sensor_positions(self):
        # Calculate positions of left and right sensors
        left_x = self.x + self.sensor_offset * np.cos(self.angle + np.pi/2)
        left_y = self.y + self.sensor_offset * np.sin(self.angle + np.pi/2)
        right_x = self.x + self.sensor_offset * np.cos(self.angle - np.pi/2)
        right_y = self.y + self.sensor_offset * np.sin(self.angle - np.pi/2)
        return (left_x, left_y), (right_x, right_y)
    
    def sense_light(self, light_source):
        left_sensor, right_sensor = self.get_sensor_positions()
        # Calculate distances to light source
        left_distance = np.sqrt((left_sensor[0] - light_source[0])**2 + 
                              (left_sensor[1] - light_source[1])**2)
        right_distance = np.sqrt((right_sensor[0] - light_source[0])**2 + 
                               (right_sensor[1] - light_source[1])**2)
        # Convert distance to intensity (inverse square law)
        left_intensity = 1 / (left_distance**2 + 0.1)  # Adding 0.1 to avoid division by zero
        right_intensity = 1 / (right_distance**2 + 0.1)
        return left_intensity, right_intensity
    
    def calculate_wheel_speeds(self, left_intensity, right_intensity):
        # Default implementation: direct connection (Vehicle2a behavior)
        self.left_wheel = right_intensity * self.speed
        self.right_wheel = left_intensity * self.speed
        return self.left_wheel, self.right_wheel 