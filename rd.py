import simpy
import random
import numpy as np


wait_times=[]
completed=[]
doctor_queue=[]
arrivals=0

def customer(env, name, server):
 global arrivals
 arrival_time = env.now
 print(f"{name} arrives at {arrival_time:.2f}")
 g=len(doctor_queue)
 if g > 4:
  print("QUEUE FULL!!")
 else:
  arrivals+=1
  doctor_queue.append('x')
  with server.request() as request:
   yield request
   wait = (env.now - arrival_time)
   wait_times.append(wait)
   print(f"{name} waits {wait:.2f} units")
   service_time = random.expovariate(1.0 / 5)
   yield env.timeout(service_time)
   completed.append('x')
   print(f"{name} leaves at {env.now:.2f}")
   doctor_queue.pop(0)
def generate_customers(env, server):
 i = 1
 while True:
  env.process(customer(env, f"Customer {i}", server))
  yield env.timeout(random.expovariate(1/3))
  i += 1

Time= 50
env = simpy.Environment()
server = simpy.Resource(env, capacity=1)
env.process(generate_customers(env, server))
env.run(until=50) 

print("#########DATA ANALYSIS ######### \n")
complete=len(completed)+1
averagewaiting_time=np.mean(wait_times)
Arrival_rate=arrivals/Time
Service_rate =complete/Time
utilization=Arrival_rate/Service_rate

print(f"Total customer arrivals are : {arrivals}")
print(f"Total customers serviced are : {complete}")
print (f"Wait times are: {wait_times}") 
print (f"Average Waiting time is: {averagewaiting_time}") 
print(f"The arrival rate is : {Arrival_rate}")
print(f"The service rate is : {Service_rate}")
print(f"System utilization is {utilization}")
