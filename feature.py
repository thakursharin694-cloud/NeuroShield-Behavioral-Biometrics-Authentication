import pandas as pd

FEATURES = ["avg_distance", "avg_speed", "mouse_count",
            "avg_dwell", "avg_flight", "key_count"]

def extract(events):
    mouse = [e for e in events if e["type"] == "mousemove"]
    keys = sorted([e for e in events if e["type"] in ("keydown", "keyup")],
                  key=lambda e: e["time"])

    avg_dist = avg_speed = 0
    if len(mouse) > 1:
        m = pd.DataFrame(mouse).sort_values("time")
        d = (m["x"].diff().fillna(0)**2 + m["y"].diff().fillna(0)**2) ** 0.5
        dt = m["time"].diff().fillna(1).replace(0, 1)
        avg_dist, avg_speed = d.mean(), (d / dt).mean()

    downs, dwell, flight, last_up = {}, [], [], None
    for e in keys:
        if e["type"] == "keydown":
            if last_up and e["time"] - last_up < 2000:
                flight.append(e["time"] - last_up)
            downs[e["key"]] = e["time"]
        else:
            if e["key"] in downs:
                dwell.append(e["time"] - downs.pop(e["key"]))
            last_up = e["time"]

    avg = lambda x: sum(x) / len(x) if x else 0
    return {"avg_distance": avg_dist, "avg_speed": avg_speed,
            "mouse_count": len(mouse), "avg_dwell": avg(dwell),
            "avg_flight": avg(flight), "key_count": len(keys)}