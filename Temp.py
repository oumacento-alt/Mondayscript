def control_heater(temperature):
    if temperature < 10:
        print("Temperature:", temperature, "°C → Heater ON")
        return "ON"
    elif temperature > 30:
        print("Temperature:", temperature, "°C → Heater OFF")
        return "OFF"
    else:
        print("Temperature:", temperature, "°C → No change")
        return "NO CHANGE"


# Example usage (simulate readings)
temperatures = [5, 12, 28, 35, 8]

for temp in temperatures:
    control_heater(temp)

# --- Chicken Feeding Function ---
def feed_chickens():
    print("🐔 Feeding chickens now...")


# --- Main System Loop ---
last_feed_time = time.time()

FEED_INTERVAL = 3 * 60 * 60  # 3 hours in seconds

while True:
    # Temperature regulation
    temp = get_temperature()
    control_heater(temp)

    # Check if it's time to feed chickens
    current_time = time.time()
    if current_time - last_feed_time >= FEED_INTERVAL:
        feed_chickens()
        last_feed_time = current_time  # reset timer

    time.sleep(2)  # check every 2 seconds