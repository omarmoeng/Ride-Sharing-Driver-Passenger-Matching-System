import csv
import matplotlib.pyplot as plt

def draw_map(filename="matched_results.csv"):
    px, py, dx, dy, lines = [], [], [], [], []
    with open(filename, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            px.append(float(row["passenger_x"])); py.append(float(row["passenger_y"]))
            dx.append(float(row["driver_x"])); dy.append(float(row["driver_y"]))
            lines.append(((float(row["passenger_x"]), float(row["passenger_y"])),
                          (float(row["driver_x"]), float(row["driver_y"]))))
    plt.figure(figsize=(8,8))
    plt.scatter(px, py, c='blue', marker='o', s=80, label='Passengers')
    plt.scatter(dx, dy, c='red', marker='s', s=100, label='Drivers')
    for (x1,y1), (x2,y2) in lines: plt.plot([x1,x2], [y1,y2], 'g-', linewidth=1.5)
    plt.xlim(-5,105); plt.ylim(-5,105); plt.grid(True, linestyle='--', alpha=0.3)
    plt.legend(); plt.title("Ride-Sharing Greedy Matching (Bonus)");
    plt.show()
if __name__ == "__main__": draw_map()
