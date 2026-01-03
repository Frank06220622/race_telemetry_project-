import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data/telemetry.csv")

average_speed = data["speed_kmh"].mean()
max_speed = data["speed_kmh"].max()

print(f"Average speed: {average_speed:.2f} km/h")
print(f"Max speed: {max_speed} km/h")

plt.plot(data["lap"], data["speed_kmh"])
plt.xlabel("Lap")
plt.ylabel("Speed (km/h)")
plt.title("Speed over Laps")
plt.show()

# Mean throttle
average_throttle = data['throttle_percent'].mean()
print(f'Average throttle : {average_throttle:.2f}%')

# Plot throttle vs lap
plt.plot(data["lap"],data['throttle_percent'], color='orange')
plt.xlabel('lap')
plt.ylabel('throttle (%)')
plt.title('throttle over laps')
plt.show()

# Lap with max speed 
max_speed_lap = data.loc[data['speed_kmh'].idxmax()]
print(f'Lap with max speed: {int(max_speed_lap["lap"])}, Throttle :{max_speed_lap["throttle_percent"]}%')

# Combined plot: speed, throttle, brake
plt.figure(figsize=(10,6))
plt.plot(data["lap"], data["speed_kmh"], label="Speed (km/h)", marker='o')
plt.plot(data["lap"], data["throttle_percent"], label="Throttle (%)", marker='x')
plt.plot(data["lap"], data["brake_percent"], label="Brake (%)", marker='s')
plt.xlabel("Lap")
plt.ylabel("Value")
plt.title("Race Telemetry Overview")
plt.legend()
plt.grid(True)
plt.show()