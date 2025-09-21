
# Synthetic PLC Control Logic

FLOW_THRESHOLD = 150.0
TEMPERATURE_SETPOINT = 75.0
PRESSURE_LIMIT = 100.0

def read_sensor_data():
    """Simulates reading sensor inputs from various industrial sensors."""
    # In a real system, this would interface with hardware
    flow_sensor = 145.0
    temp_sensor = 74.5
    pressure_sensor = 98.2
    return flow_sensor, temp_sensor, pressure_sensor

def regulate_flow_valve(sensor_input):
    """
    Simulates the regulation of a flow valve based on sensor input.
    This function is critical for maintaining desired flow rates.
    """
    current_flow = sensor_input
    if current_flow > FLOW_THRESHOLD:
        # Decrease flow
        print(f"Flow {current_flow} exceeds threshold. Decreasing valve opening.")
        return "DECREASE_FLOW"
    elif current_flow < FLOW_THRESHOLD - 5: # Small hysteresis
        # Increase flow
        print(f"Flow {current_flow} below threshold. Increasing valve opening.")
        return "INCREASE_FLOW"
    else:
        print(f"Flow {current_flow} within acceptable range.")
        return "MAINTAIN_FLOW"

def control_temperature(current_temp):
    """Controls the heating/cooling elements to maintain temperature."""
    if current_temp < TEMPERATURE_SETPOINT:
        print(f"Temperature {current_temp} below setpoint. Activating heater.")
        return "ACTIVATE_HEATER"
    elif current_temp > TEMPERATURE_SETPOINT + 1:
        print(f"Temperature {current_temp} above setpoint. Activating cooler.")
        return "ACTIVATE_COOLER"
    else:
        print(f"Temperature {current_temp} stable.")
        return "MAINTAIN_TEMP"

def monitor_pressure(current_pressure):
    """Monitors system pressure and triggers alerts if limits are exceeded."""
    if current_pressure > PRESSURE_LIMIT:
        print(f"WARNING: Pressure {current_pressure} exceeds limit! Initiating shutdown sequence.")
        return "EMERGENCY_SHUTDOWN"
    else:
        print(f"Pressure {current_pressure} within safe limits.")
        return "PRESSURE_OK"

def main_control_loop():
    """The main loop for the PLC control system."""
    print("Starting PLC Control System...")
    while True:
        flow, temp, pressure = read_sensor_data()

        flow_action = regulate_flow_valve(flow)
        temp_action = control_temperature(temp)
        pressure_status = monitor_pressure(pressure)

        # Log actions and status (in a real system, this would go to a SCADA system)
        print(f"Actions: Flow: {flow_action}, Temp: {temp_action}, Pressure: {pressure_status}")

        if pressure_status == "EMERGENCY_SHUTDOWN":
            print("Emergency shutdown initiated. Exiting control loop.")
            break

        # Simulate a delay for the next control cycle
        # time.sleep(1) # In a real system, this would be a fixed scan time

if __name__ == "__main__":
    main_control_loop()
