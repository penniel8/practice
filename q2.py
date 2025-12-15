
SERVICE_CHARGE = 15.00


consumption = float(input("Total water consumption for the month (in cubic meters): "))


consumption_cost = 0.0


if consumption <= 15:
    consumption_cost = consumption * 0.90

elif consumption <= 30:
    consumption_cost = (15 * 0.90) + ((consumption - 15) * 1.20)

else:
    consumption_cost = (15 * 0.90) + (15 * 1.20) + ((consumption - 30) * 1.80)


total_bill = SERVICE_CHARGE + consumption_cost


print("\n--- Monthly Water Bill Summary ---")
print(f"Consumption: {consumption} m3")
print("Service Charge: GHS 15.00")
print(f"Consumption Cost: GHS {round(consumption_cost, 2)}")
print(f"Total Bill: GHS {round(total_bill, 2)}")
