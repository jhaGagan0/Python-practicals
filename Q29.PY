print("Gagan jha")
print("E.no.-03217702024")
print()

import pickle
data = {"name": "Gagan", "age": 21, "course": "BCA"}
with open("data.pkl", "wb") as f:
    pickle.dump(data, f)
with open("data.pkl", "rb") as f:
    content = pickle.load(f)
print("Loaded Data:", content)
