import math
import random

def euclidean_distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def greedy_matching(passengers, drivers):
    remaining_passengers = passengers.copy()
    remaining_drivers = drivers.copy()
    matched_pairs = []
    while remaining_drivers:
        best_pair = None
        best_dist = float('inf')
        for p in remaining_passengers:
            for d in remaining_drivers:
                dist = euclidean_distance(p["coords"], d["coords"])
                if dist < best_dist:
                    best_dist = dist
                    best_pair = (p, d)
        p, d = best_pair
        matched_pairs.append({
            "passenger_id": p["id"], "driver_id": d["id"],
            "distance": round(best_dist, 4),
            "passenger_coords": p["coords"], "driver_coords": d["coords"]
        })
        remaining_passengers.remove(p)
        remaining_drivers.remove(d)
    return matched_pairs, remaining_passengers

def random_matching(passengers, drivers, seed=42):
    random.seed(seed)
    shuffled_passengers = random.sample(passengers, len(drivers))
    shuffled_drivers = drivers.copy()
    random.shuffle(shuffled_drivers)
    matched_pairs = []
    for p, d in zip(shuffled_passengers, shuffled_drivers):
        dist = euclidean_distance(p["coords"], d["coords"])
        matched_pairs.append({"passenger_id": p["id"], "driver_id": d["id"], "distance": round(dist, 4)})
    return matched_pairs
