import csv
from task2 import greedy_matching, random_matching

def load_and_prepare_data(filepath="dataset.csv"):
    passengers, drivers, all_points = [], [], []
    with open(filepath, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            entity = {"id": row["id"], "x": float(row["x"]), "y": float(row["y"]),
                      "type": row["type"], "coords": (float(row["x"]), float(row["y"]))}
            all_points.append(entity)
            if row["type"] == "passenger": passengers.append(entity)
            elif row["type"] == "driver": drivers.append(entity)
    return passengers, drivers, all_points

def calculate_stats(matched_pairs):
    total = sum(p["distance"] for p in matched_pairs)
    return {"total": round(total,4), "average": round(total/len(matched_pairs),4), "count": len(matched_pairs)}

def print_final_lists(passengers, drivers, matched_pairs, unmatched, stats):
    print("="*60)
    print("           System Developer Output - Task 3")
    print("="*60)
    print("\n(1) Greedy Matched Pairs:")
    for i, p in enumerate(matched_pairs, 1):
        print(f"  {i}. {p['passenger_id']} -> {p['driver_id']} : {p['distance']}")
    print(f"\n(2) Total combined pickup distance: {stats['total']}")
    print(f"(3) Average pickup distance: {stats['average']}")
    print(f"\n(4) Unmatched passengers ({len(unmatched)}):")
    for u in unmatched: print(f"    - {u['id']}")
    random_pairs = random_matching(passengers, drivers, seed=42)
    rand_stats = calculate_stats(random_pairs)
    print("\n(5) Comparison:")
    print(f"    Greedy Total: {stats['total']}  |  Random Total: {rand_stats['total']}")
    improvement = (rand_stats['total'] - stats['total']) / rand_stats['total'] * 100
    print(f"    Greedy is {improvement:.2f}% better.")

def save_for_gui(matched_pairs, all_points, filename="matched_results.csv"):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["passenger_id","driver_id","passenger_x","passenger_y","driver_x","driver_y","distance"])
        for p in matched_pairs:
            writer.writerow([p["passenger_id"], p["driver_id"], p["passenger_coords"][0], p["passenger_coords"][1],
                             p["driver_coords"][0], p["driver_coords"][1], p["distance"]])

if __name__ == "__main__":
    passengers, drivers, all_points = load_and_prepare_data("dataset.csv")
    print(f"Loaded {len(passengers)} passengers, {len(drivers)} drivers.")
    matched_pairs, unmatched = greedy_matching(passengers, drivers)
    stats = calculate_stats(matched_pairs)
    print_final_lists(passengers, drivers, matched_pairs, unmatched, stats)
    save_for_gui(matched_pairs, all_points)
