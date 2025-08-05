import simpy
import random
import matplotlib.pyplot as plt
from collections import defaultdict
from matplotlib.backends.backend_pdf import PdfPages


wait_times = defaultdict(list)
Time_points=[]
Doctor_use=[]
patients_treated=[]
preempted_patients=[]


Triage_probabilities=[0.1,0.15,0.3,0.25,0.2]
Treatment_Time={1:30,
                2:24,
                3:18,
                4:12,
                5:6}

def hospital(env,name,doctor,triage_level):
  print(f"Time {env.now:.2f} :{name} arrives in the hospital ")
  yield env.timeout(1)
  print(f"Time {env.now:.2f} :{name} is assigned triage level {triage_level} after arrival")

  arrival_time = env.now
  while True:
    with doctor.request(priority=triage_level,preempt=True) as request:
     
     try:
      yield request
      wait_time=env.now-arrival_time
      wait_times[triage_level].append(wait_time)
      print(f"Time {env.now:.2f}: {name} starts getting attended by the doctor")
      yield env.timeout(Treatment_Time[triage_level])
      print(f"Time {env.now:.2f}: {name} completes treatment")
      patients_treated.append(name)
      break
     except simpy.Interrupt:
       print(f"Time {env.now:.2f}: Interrupt occurs")
       preempted_patients.append({name})
       yield env.timeout(2)

def patient_generator(env,doctor):
  i=0
  while True:
    i+=1
    triage=random.choices(range(1,6),Triage_probabilities)
    triage_level=triage[0]
    env.process(hospital(env,(f"Patient {i}"),doctor,triage_level))
    yield env.timeout(random.expovariate(1/2))

def increment(env,doctor):
  while True:
   Time_points.append(env.now)
   current_use = len(doctor.users)
   Doctor_use.append(current_use)
   yield env.timeout(5)
   
  
env=simpy.Environment()
doctor=simpy.PreemptiveResource(env,capacity=3)
env.process(patient_generator(env,doctor))
env.process(increment(env,doctor))
env.run(until=500)

step = 5  
total_time = Time_points[-1]
cumulative_used_time = sum(u * step for u in Doctor_use)
total_available_time = doctor.capacity * total_time
utilization = cumulative_used_time / total_available_time

avg_wait_dict = {}
print("\nAverage Wait Time by Triage Level:")
for level in sorted(wait_times):
    avg = sum(wait_times[level]) / len(wait_times[level])
    avg_wait_dict[level] = avg
    print(f"  Triage {level}: {avg:.2f} seconds")

triage_levels = sorted(avg_wait_dict.keys())
avg_values = [avg_wait_dict[level] for level in triage_levels]

with PdfPages("hospital_simulation_report.pdf") as pdf:

    # === Page 1: Summary Text ===
    fig, ax = plt.subplots(figsize=(8.5, 11))  # Letter size

    text = f"""=== HOSPITAL SIMULATION SUMMARY ===

Total patients treated: {len(patients_treated)}
Total preempted patients: {len(preempted_patients)}
Doctor Utilization: {utilization:.2%}

Average Wait Time by Triage Level:"""

    for level in sorted(avg_wait_dict):
        avg = avg_wait_dict[level]
        text += f"\n  Triage {level}: {avg:.2f} seconds"

    ax.axis("off")
    ax.text(0, 1, text, va="top", fontsize=12, family="monospace")
    pdf.savefig(fig)
    plt.close()

    # === Page 2: Average Wait Time Bar Chart ===
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(triage_levels, avg_values, color='skyblue')
    ax.set_xlabel("Triage Level")
    ax.set_ylabel("Average Wait Time (seconds)")
    ax.set_title("Average Wait Time per Triage Level")
    ax.grid(axis='y')
    pdf.savefig(fig)
    plt.close()

    # === Page 3: Doctor Utilization Line Plot ===
    util_percent = [u / doctor.capacity * 100 for u in Doctor_use]

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(Time_points, util_percent, color='orange', label='Doctor Utilization ')
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("number of doctors occupied")
    ax.set_title("Doctor Utilization Over Time")
    ax.grid(True)
    ax.legend()
    ax.set_ylim(0, 3)
    pdf.savefig(fig)
    plt.close()