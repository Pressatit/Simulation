import numpy as np
import matplotlib.pyplot as plt
import pandas as pd # For data analysis and presentation
# --- Simulation Parameters ---
RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)
NUM_SIMULATED_DAYS = 10000 # Number of "simulated days"
OPERATING_HOURS_PER_DAY = 12 # hours
# --- Model Parameters (based on observations/estimates) ---
# Customer arrivals: Poisson distribution for count of events in a fixed interval
# Let's say, on average, 5 customers arrive per hour.
AVG_CUSTOMERS_PER_HOUR = 5
# Probability that an arriving customer requests a ride
PROB_REQUESTS_RIDE = 0.75 # 75% of customers actually want a ride

# Ride prices: Let's assume a Normal distribution for ride prices (in KES)
# A typical short ride might be KES 150, with some variation.
MEAN_RIDE_PRICE_KES = 150
STD_DEV_RIDE_PRICE_KES = 30 # KES 30 standard deviation
# --- Data Storage ---
daily_earnings_results = []
print(f"--- Monte Carlo Simulation: Bodaboda Stand Daily Earnings ({NUM_SIMULATED_DAYS} Days) ---")
# --- Monte Carlo Simulation Loop ---
for day in range(NUM_SIMULATED_DAYS):
 daily_earnings = 0
 for hour in range(OPERATING_HOURS_PER_DAY):
  num_customers_this_hour = np.random.poisson(AVG_CUSTOMERS_PER_HOUR)
 for _ in range(num_customers_this_hour):
  if np.random.rand() < PROB_REQUESTS_RIDE:
   ride_price = max(100, np.random.normal(MEAN_RIDE_PRICE_KES,STD_DEV_RIDE_PRICE_KES))
   daily_earnings += ride_price
 daily_earnings_results.append(daily_earnings)
print("Simulation complete. Analyzing results...\n")
average_daily_earnings = np.mean(daily_earnings_results)
print(f"1. Estimated Average Daily Earnings: KES {average_daily_earnings:,.2f}")

min_earnings = np.min(daily_earnings_results)
max_earnings = np.max(daily_earnings_results)

print(f"2. Range of Daily Earnings: KES {min_earnings:,.2f} (Min) to KES {max_earnings:,.2f}(Max)")
# 3.
# Let's say the owner targets KES 1500 per day.
TARGET_EARNINGS = 1500
num_days_above_target = np.sum(np.array(daily_earnings_results) >= TARGET_EARNINGS)
probability_above_target = num_days_above_target / NUM_SIMULATED_DAYS * 100
print(f"3. Probability of Earning KES {TARGET_EARNINGS:,}+ per day: {probability_above_target:.2f}%")
# 4. Risk of a Very Low-Earning Day (e.g., less than KES 500)
LOW_EARNINGS_THRESHOLD = 500
num_days_below_threshold = np.sum(np.array(daily_earnings_results) < LOW_EARNINGS_THRESHOLD)
probability_below_threshold = num_days_below_threshold / NUM_SIMULATED_DAYS * 100
print(f"4. Risk (Probability) of Earning Less Than KES {LOW_EARNINGS_THRESHOLD:,} per day: {probability_below_threshold:.2f}%")
# --- Visualization of the Distribution of Earnings ---"

plt.figure(figsize=(10, 6))
plt.hist(daily_earnings_results, bins=50, edgecolor='black', alpha=0.7, color='skyblue')
plt.axvline(average_daily_earnings, color='red', linestyle='dashed', linewidth=2, label=f'Average: KES {average_daily_earnings:,.0f}')
plt.axvline(TARGET_EARNINGS, color='green', linestyle='dashed', linewidth=2, label=f'Target: KES {TARGET_EARNINGS:,}')
plt.axvline(LOW_EARNINGS_THRESHOLD, color='purple', linestyle='dashed', linewidth=2,label=f'Risk Threshold: KES {LOW_EARNINGS_THRESHOLD:,}')

plt.title(f'Distribution of Daily Earnings over {NUM_SIMULATED_DAYS:,} Simulated Days')

plt.xlabel('Daily Earnings (KES)')

plt.ylabel('Frequency (Number of Days)')
plt.legend()
plt.grid(axis='y', alpha=0.75)
plt.show()
# --- Export Results (Optional, for further analysis/reporting) ---
df_earnings = pd.DataFrame(daily_earnings_results, columns=['Daily_Earnings_KES'])
output_filename = 'bodaboda_daily_earnings.csv'
df_earnings.to_csv(output_filename, index=False)
print(f"\nDaily earnings data saved to '{output_filename}'.")