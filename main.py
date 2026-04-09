import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import os
from vehicle2b import BraitenbergVehicle2b
from vehicle_constant_speed import BraitenbergVehicleConstantSpeed
from vehicle_constant_rotation import BraitenbergVehicleConstantRotation
from vehicle_constant_speed_rotation import BraitenbergVehicleConstantSpeedRotation

# Simulation parameters
MAX_SIMULATION_TIME = 2000 # seconds
LIVE_PLOTTING = False  # Set to False to only show final visualization
DT = 1  # Time step for continuous vehicles

# Set up the simulation
fig_sim = plt.figure(figsize=(8, 8))
ax_main = fig_sim.add_subplot(111)
ax_main.set_xlim(-5, 5)
ax_main.set_ylim(-5, 5)
ax_main.set_xlabel('X Position', fontsize=12)
ax_main.set_ylabel('Y Position', fontsize=12)

# Figure 2: Stimulus intensities (2x1)
fig_stimulus = plt.figure(figsize=(8, 6))
gs_stimulus = fig_stimulus.add_gridspec(2, 1, hspace=0.6)
ax_left_stimulus = fig_stimulus.add_subplot(gs_stimulus[0, 0])
ax_left_stimulus.set_xlabel('Time')
ax_left_stimulus.set_ylabel('Intensity')

ax_right_stimulus = fig_stimulus.add_subplot(gs_stimulus[1, 0])
ax_right_stimulus.set_xlabel('Time')
ax_right_stimulus.set_ylabel('Intensity')

# Figure 3: Wheel speeds (2x1)
fig_wheels = plt.figure(figsize=(8, 6))
gs_wheels = fig_wheels.add_gridspec(2, 1, hspace=0.6)
ax_left_wheel = fig_wheels.add_subplot(gs_wheels[0, 0])
ax_left_wheel.set_xlabel('Time')
ax_left_wheel.set_ylabel('Speed')

ax_right_wheel = fig_wheels.add_subplot(gs_wheels[1, 0])
ax_right_wheel.set_xlabel('Time')
ax_right_wheel.set_ylabel('Speed')

# Figure 4: linear and angular speeds (2x1)
fig_speeds = plt.figure(figsize=(8, 6))
gs_speeds = fig_speeds.add_gridspec(2, 1, hspace=0.6)
ax_speed = fig_speeds.add_subplot(gs_speeds[0, 0])
ax_speed.set_xlabel('Time')
ax_speed.set_ylabel('Speed')

ax_angular = fig_speeds.add_subplot(gs_speeds[1, 0])
ax_angular.set_xlabel('Time')
ax_angular.set_ylabel('Speed')

# Create figures directory and subdirectories for each vehicle type
os.makedirs('figures', exist_ok=True)
os.makedirs('figures/vehicle2b', exist_ok=True)
os.makedirs('figures/constant_speed', exist_ok=True)
os.makedirs('figures/constant_rotation', exist_ok=True)
os.makedirs('figures/constant_speed_rotation', exist_ok=True)

# Create vehicles and stimulus source
vehicle2b = BraitenbergVehicle2b(x=-1, y=-2, angle=0)
vehicle_constant_speed = BraitenbergVehicleConstantSpeed(x=-1, y=-2, angle=0)
vehicle_constant_rotation = BraitenbergVehicleConstantRotation(x=-1, y=-2, angle=0)
vehicle_constant_speed_rotation = BraitenbergVehicleConstantSpeedRotation(x=-1, y=4, angle=0, normalization_sum=10, intensity_diff=.5)
stimulus_source = (1, 1)

# Choose which vehicle to use
vehicle = vehicle2b  # Change this to switch between vehicles

# Initialize histories
time = 0
position_history = []
time_history = []
speed_history = []
left_wheel_history = []
right_wheel_history = []
left_stimulus_history = []
right_stimulus_history = []
angular_speed_history = []

def update_histories(left_stimulus, right_stimulus):
    """Update all history lists with current values"""
    position_history.append((vehicle.x, vehicle.y))
    time_history.append(time)
    speed_history.append(vehicle.centroid_speed)
    left_wheel_history.append(vehicle.left_wheel_speed)
    right_wheel_history.append(vehicle.right_wheel_speed)
    left_stimulus_history.append(left_stimulus)
    right_stimulus_history.append(right_stimulus)
    angular_speed_history.append(vehicle.angular_speed)

def plot_stimulus_source():
    """Plot the stimulus source with rays"""
    ax_main.plot(stimulus_source[0], stimulus_source[1], 'o', color='orange', markersize=20, alpha=0.5)
    ray_length = 0.5
    for angle in np.linspace(0, 2*np.pi, 8, endpoint=False):
        ray_end_x = stimulus_source[0] + ray_length * np.cos(angle)
        ray_end_y = stimulus_source[1] + ray_length * np.sin(angle)
        ax_main.plot([stimulus_source[0], ray_end_x], [stimulus_source[1], ray_end_y], '-', color='orange', alpha=0.5)

def plot_vehicle():
    """Plot the vehicle and its path"""
    if len(position_history) > 1:
        x_hist, y_hist = zip(*position_history)
        ax_main.plot(x_hist, y_hist, 'b-', alpha=0.3)
    
    ax_main.plot(vehicle.x, vehicle.y, 'ro', markersize=10)
    direction_x = vehicle.x + 0.5 * np.cos(vehicle.angle)
    direction_y = vehicle.y + 0.5 * np.sin(vehicle.angle)
    ax_main.plot([vehicle.x, direction_x], [vehicle.y, direction_y], 'r-')
    
    # Plot sensors
    left_sensor, right_sensor = vehicle.get_sensor_positions()
    ax_main.plot(left_sensor[0], left_sensor[1], 'go', markersize=5)
    ax_main.plot(right_sensor[0], right_sensor[1], 'go', markersize=5)
    
    # Set axis labels
    ax_main.set_xlabel('X Position', fontsize=12)
    ax_main.set_ylabel('Y Position', fontsize=12)

def plot_metrics():
    """Plot all metric graphs"""
    # Store current labels
    speed_xlabel = ax_speed.get_xlabel()
    speed_ylabel = ax_speed.get_ylabel()
    left_wheel_xlabel = ax_left_wheel.get_xlabel()
    left_wheel_ylabel = ax_left_wheel.get_ylabel()
    right_wheel_xlabel = ax_right_wheel.get_xlabel()
    right_wheel_ylabel = ax_right_wheel.get_ylabel()
    left_stimulus_xlabel = ax_left_stimulus.get_xlabel()
    left_stimulus_ylabel = ax_left_stimulus.get_ylabel()
    right_stimulus_xlabel = ax_right_stimulus.get_xlabel()
    right_stimulus_ylabel = ax_right_stimulus.get_ylabel()
    angular_xlabel = ax_angular.get_xlabel()
    angular_ylabel = ax_angular.get_ylabel()
    
    # Clear and replot    
    ax_left_wheel.clear()
    ax_left_wheel.plot(time_history, left_wheel_history, 'r-')
    ax_left_wheel.set_xlim(0, max(time_history))
    ax_left_wheel.set_ylim(0, 2)
    ax_left_wheel.set_xlabel('Time')
    ax_left_wheel.set_ylabel(left_wheel_ylabel)
    ax_left_wheel.text(0.5, 1.05, 'Speed of the left wheel', 
                      horizontalalignment='center', transform=ax_left_wheel.transAxes, fontsize=14)
    
    ax_right_wheel.clear()
    ax_right_wheel.plot(time_history, right_wheel_history, 'g-')
    ax_right_wheel.set_xlim(0, max(time_history))
    ax_right_wheel.set_ylim(0, 2)
    ax_right_wheel.set_xlabel('Time')
    ax_right_wheel.set_ylabel(right_wheel_ylabel)
    ax_right_wheel.text(0.5, 1.05, 'Speed of the right wheel', 
                       horizontalalignment='center', transform=ax_right_wheel.transAxes, fontsize=14)
    
    ax_left_stimulus.clear()
    ax_left_stimulus.plot(time_history, left_stimulus_history, 'm-')
    ax_left_stimulus.set_xlim(0, max(time_history))
    ax_left_stimulus.set_ylim(0, max(1, max(left_stimulus_history) * 1.1))
    ax_left_stimulus.set_xlabel('Time')
    ax_left_stimulus.set_ylabel(left_stimulus_ylabel)
    ax_left_stimulus.text(0.5, 1.05, 'Stimulus intensity at left sensor', 
                      horizontalalignment='center', transform=ax_left_stimulus.transAxes, fontsize=14)
    
    ax_right_stimulus.clear()
    ax_right_stimulus.plot(time_history, right_stimulus_history, 'c-')
    ax_right_stimulus.set_xlim(0, max(time_history))
    ax_right_stimulus.set_ylim(0, max(1, max(right_stimulus_history) * 1.1))
    ax_right_stimulus.set_xlabel('Time')
    ax_right_stimulus.set_ylabel(right_stimulus_ylabel)
    ax_right_stimulus.text(0.5, 1.05, 'Stimulus intensity at right sensor', 
                       horizontalalignment='center', transform=ax_right_stimulus.transAxes, fontsize=14)
    
    ax_speed.clear()
    ax_speed.plot(time_history, speed_history, 'b-')
    ax_speed.set_xlim(0, max(time_history))
    ax_speed.set_ylim(0, max(1, max(speed_history) * 1.1))
    ax_speed.set_xlabel('Time')
    ax_speed.set_ylabel(speed_ylabel)
    ax_speed.text(0.5, 1.05, 'Linear speed of the vehicle', 
                 horizontalalignment='center', transform=ax_speed.transAxes, fontsize=14)
    
    ax_angular.clear()
    ax_angular.plot(time_history, np.abs(angular_speed_history), 'y-')
    ax_angular.set_xlim(0, max(time_history))
    ax_angular.set_ylim(0, max(1, max(angular_speed_history) * 1.1))
    ax_angular.set_xlabel('Time')
    ax_angular.set_ylabel(angular_ylabel)
    ax_angular.text(0.5, 1.05, 'Angular speed of the vehicle', 
                   horizontalalignment='center', transform=ax_angular.transAxes, fontsize=14)
    ax_angular.axhline(y=0, color='k', linestyle='--', alpha=0.3)

def final_visualization():
    """Show the complete simulation history"""
    # Set title based on vehicle type
    if isinstance(vehicle, BraitenbergVehicle2b):
        title = 'Braitenberg Vehicle 2b - Trajectory'
    elif isinstance(vehicle, BraitenbergVehicleConstantSpeed):
        title = 'Braitenberg Vehicle 2b (Constant linear peed) - Trajectory'
    elif isinstance(vehicle, BraitenbergVehicleConstantRotation):
        title = 'Braitenberg Vehicle 2b (Constant angular speed) - Trajectory'
    else:  # BraitenbergVehicleConstantSpeedRotation
        title = 'Braitenberg Vehicle 2b (Constant linear speed & \n angular speed) - Trajectory'
        
    fig_sim.suptitle(title, y=0.95, fontsize=16)
    
    # Clear and update all plots
    ax_main.clear()
    ax_main.set_xlim(-5, 5)
    ax_main.set_ylim(-5, 5)
    
    # Plot everything
    plot_stimulus_source()
    plot_vehicle()
    plot_metrics()
    
    # Save figures
    if isinstance(vehicle, BraitenbergVehicle2b):
        subfolder = 'vehicle2b'
    elif isinstance(vehicle, BraitenbergVehicleConstantSpeed):
        subfolder = 'constant_speed'
    elif isinstance(vehicle, BraitenbergVehicleConstantRotation):
        subfolder = 'constant_rotation'
    else:  # BraitenbergVehicleConstantSpeedRotation
        subfolder = 'constant_speed_rotation'
    
    # Save figures
    fig_sim.savefig(f'figures/{subfolder}/simulation.png', dpi=300, bbox_inches='tight')
    fig_stimulus.savefig(f'figures/{subfolder}/stimulus_intensities.png', dpi=300, bbox_inches='tight')
    fig_wheels.savefig(f'figures/{subfolder}/wheel_speeds.png', dpi=300, bbox_inches='tight')
    fig_speeds.savefig(f'figures/{subfolder}/speeds.png', dpi=300, bbox_inches='tight')
    
    # Show figures
    plt.show()

# Animation update function
def update_frame(frame):
    global time
    if time >= MAX_SIMULATION_TIME:
        if not LIVE_PLOTTING:
            final_visualization()
        return
    time += DT
    
    # Update vehicle
    left_stimulus, right_stimulus = vehicle.update(stimulus_source)
    update_histories(left_stimulus, right_stimulus)
    
    if LIVE_PLOTTING:
        ax_main.clear()
        ax_main.set_xlim(-5, 5)
        ax_main.set_ylim(-5, 5)
        plot_stimulus_source()
        plot_vehicle()
        plot_metrics()
    
    return ax_main

# Create animation
if LIVE_PLOTTING:
    anim = FuncAnimation(fig_sim, update_frame, frames=None, interval=50, blit=False)
    plt.show()
else:
    # Run simulation without animation
    while time < MAX_SIMULATION_TIME:
        update_frame(None)
    
    # Show final visualization
    final_visualization() 