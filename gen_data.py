import csv, random
from datetime import date, timedelta

random.seed(21)
airlines = ["IndiGo","Air India","SpiceJet","Vistara","GoFirst","AkasaAir"]
airports = ["DEL","BOM","BLR","HYD","MAA","CCU","PNQ","AMD","GOI","COK"]
routes = []
for a in airports:
    for b in airports:
        if a != b:
            routes.append((a,b))

start = date(2025,1,1)
rows = []
flight_no = 1000
for _ in range(6000):
    org, dest = random.choice(routes)
    airline = random.choice(airlines)
    d = start + timedelta(days=random.randint(0,364))
    sched_hour = random.randint(5,22)
    delay_chance = random.random()
    if delay_chance < 0.55:
        delay_min = max(0, int(random.gauss(3,4)))
    elif delay_chance < 0.85:
        delay_min = random.randint(15,60)
    else:
        delay_min = random.randint(60,240)
    cancelled = "Yes" if random.random() < 0.015 else "No"
    reason = "N/A"
    if delay_min > 15:
        reason = random.choice(["Weather","Technical","Air Traffic Control","Crew Availability","Airport Congestion"])
    distance_km = random.randint(300, 2400)
    flight_no += 1
    rows.append([f"FL{flight_no}", airline, org, dest, d.isoformat(), sched_hour,
                 delay_min, cancelled, reason, distance_km])

with open("data/flight_delays.csv","w",newline="") as f:
    w = csv.writer(f)
    w.writerow(["FlightNumber","Airline","Origin","Destination","FlightDate","ScheduledHour",
                "DelayMinutes","Cancelled","DelayReason","DistanceKM"])
    w.writerows(rows)
print(len(rows), "rows")
