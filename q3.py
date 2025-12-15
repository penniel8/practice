
recorded_speeds = [95, 110, 100, 85, 125, 90, 105, 115, 70, 130, 99, 101, 88]
SPEED_LIMIT = 100

speeding_violations = []
total_speed = 0


for speed in recorded_speeds:
    total_speed += speed
    if speed > SPEED_LIMIT:
        print(
            f"WARNING: Vehicle recorded at {speed} km/h. "
            f"Exceeded limit of {SPEED_LIMIT} km/h."
        )
        speeding_violations.append(speed)

total_vehicles = len(recorded_speeds)
total_violations = len(speeding_violations)
percentage_speeding = (total_violations / total_vehicles) * 100
average_speed = total_speed / total_vehicles

print("\n--- Traffic Speed Analysis Summary ---")
print(f"Total vehicles recorded: {total_vehicles}")
print(f"Total speeding violations: {total_violations}")
print(f"Percentage speeding: {round(percentage_speeding, 2)}%")
print(f"Average speed: {round(average_speed, 2)} km/h")


focused_segment = recorded_speeds[2:8]
print(
    "\nSpeeds for focused inspection segment (3rd to 8th vehicle):",
    focused_segment
)
