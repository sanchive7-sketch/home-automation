import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from features.feature_engineering import build_features

data = []
for i in range(500):
    row = {
        "power_w": 1500,
        "motion": i % 2,
        "door_recent": (i+1) % 2,
        "manual_override": 0,
        "sleep_window": 0,
        "hour": i % 24,
        "temp_inside": 24,
        "temp_outside": 22,
        "intent": "COMFORT" if i % 2 == 0 else "FORGOTTEN"
    }
    data.append(row)

df = pd.DataFrame(data)
X = pd.concat([build_features(df.drop(columns=["intent"]).iloc[i].to_dict()) for i in range(len(df))])
y = LabelEncoder().fit_transform(df["intent"])

model = RandomForestClassifier(n_estimators=100, max_depth=6)
model.fit(X, y)
joblib.dump(model, "model/model.pkl")
print("Model trained")
