import pandas as pd
import pickle
import matplotlib.pyplot as plt


from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor

df = pd.read_csv(r"C:\Users\Raidan\Desktop\Student_Performance_Analysis\data\clean_students.csv")

# target

df["average_score"] = (
    df["math_score"] +
    df["reading_score"] +
    df["writing_score"]
) / 3


# encode categorical

le = LabelEncoder()

categorical = [
"gender",
"nationality",
"parent_education",
"lunch",
"test_preparation_course"
]

for col in categorical:
    df[col] = le.fit_transform(df[col])


X = df.drop("average_score", axis=1)
y = df["average_score"]


X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# models

models = {

"LinearRegression": LinearRegression(),
"DecisionTree": DecisionTreeRegressor(),
"RandomForest": RandomForestRegressor()

}

results = {}

for name, model in models.items():

    model.fit(X_train, y_train)

    pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, pred)
    rmse = mean_squared_error(y_test, pred)**0.5
    r2 = r2_score(y_test, pred)

    results[name] = (mae, rmse, r2)

    print(name)
    print("MAE:", mae)
    print("RMSE:", rmse)
    print("R2:", r2)
    print("---------------------")


# save best model

best_model = RandomForestRegressor()

best_model.fit(X_train, y_train)

pickle.dump(best_model, open("models/student_model.pkl","wb"))

print("Model saved successfully")



importances = best_model.feature_importances_

features = X.columns

importance_df = pd.DataFrame({

"feature": features,
"importance": importances

})

importance_df = importance_df.sort_values(
    by="importance",
    ascending=False
)

print(importance_df)