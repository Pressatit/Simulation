import simpy
import random
import numpy as np
import matplotlib.pyplot as plt
MAX_FUEL=1000
START_FUEL=600
RESTOCK_FUEL=500

fuel_levels=[]
time_points=[]
fueling_time=random.expovariate(1/3)

def fuelling(env,fuel_container,name):
    START_TIME=env.now
    print(f"{name} arrives at {env.now:.2f} for fueling ")
    fuel=np.random.randint(10,61) # Random fuel amount for each car
    yield fuel_container.get(fuel)
    level=fuel_container.level
    yield env.timeout(fueling_time) # Fuelling time
    print(f"{name} leaves at {env.now:.2f} after fuelling {fuel} units ")
    print(f"The fuel level is {level}")
    
   
def Car_arrival(env,fuel_container):
    i=0
    while True:
        i+=1 
        arrival_span=np.random.randint(10,31)
        env.process(fuelling(env,fuel_container,f"Car{i}"))
        yield env.timeout(arrival_span)

def periodic_refuel(env, fuel_container):
    while True:
        yield env.timeout(100)
        yield fuel_container.put(RESTOCK_FUEL)
        print(f"[{env.now:.2f}] ⛽ Periodic refuel: Added {RESTOCK_FUEL} units. Fuel level: {fuel_container.level}")

def monitor_fuel(env, fuel_container):
    while True:
        fuel_levels.append(fuel_container.level)
        time_points.append(env.now)
        yield env.timeout(5)
env=simpy.Environment()

fuel_container=simpy.Container(env,capacity=MAX_FUEL)
fuel_container.put(START_FUEL)
env.process(Car_arrival(env,fuel_container))
env.process(periodic_refuel(env,fuel_container))
env.process(monitor_fuel(env,fuel_container))
env.run(until=300)


print("Time points:", time_points)
print("Fuel levels:", fuel_levels)
plt.figure(figsize=(10, 5))
plt.plot(time_points, fuel_levels, label='Fuel Level', color='green', linewidth=2)
plt.xlabel('Time (s)')
plt.ylabel('Fuel Level')
plt.title('Fuel Level Over Time')
plt.grid(True)
plt.show()