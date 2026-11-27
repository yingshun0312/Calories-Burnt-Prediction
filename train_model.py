import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.linear_model import LinearRegression       
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import r2_score, mean_absolute_error, root_mean_squared_error

#데이터 불러오기
df = pd.read_csv('data/calories.csv')
print(f"데이터 크기: {df.shape}")
print("결측치 확인:\n", df.isnull().sum())

#데이터 전처리
df = df.drop(columns=['User_ID'], errors='ignore')  # 불필요한 열 제거
df["Gender"] = df["Gender"].map({"male": 0, "female": 1})  # 성별 숫자로 인코딩
X = df[["Gender", "Age", "Height", "Weight", "Duration", "Heart_Rate", "Body_Temp"]]
y = df["Calories"]

#데이터 분할
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#회귀 모델 성능 비교
models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1),
    "Gradient Boosting": GradientBoostingRegressor(random_state=42)
}
print("모델 성능 비교:")
for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    rmse = root_mean_squared_error(y_test, y_pred)
    print(f"{name} - R2: {r2:.2f}, MAE: {mae:.2f}, RMSE: {rmse:.2f}")

#최적 모델 선택 및 하이퍼파라미터 튜닝
print("\n최적 모델 선택 및 하이퍼파라미터 튜닝:")
param_grid = {
    "n_estimators": [100, 200],
    "learning_rate": [0.05, 0.1],
    "max_depth": [3, 5]
}
grid_search = GridSearchCV(
    GradientBoostingRegressor(random_state=42), 
    param_grid, 
    cv=3, 
    scoring='r2', 
    n_jobs= 1
)
grid_search.fit(X_train, y_train)
best_model = grid_search.best_estimator_
best_preds = best_model.predict(X_test)
best_r2 = r2_score(y_test, best_preds)
best_mae = mean_absolute_error(y_test, best_preds)
best_rmse = root_mean_squared_error(y_test, best_preds)
print(f"최적 하이퍼파라미터: {grid_search.best_params_}")
print(f"[최종 튜닝 모델] - R2: {best_r2:.4f} ({best_r2*100:.2f}%) | MAE: {best_mae:.2f} | RMSE: {best_rmse:.2f}")

#모델 저장
joblib.dump(best_model, "calorie_model.joblib")
print("모델이 'calorie_model.joblib'로 저장되었습니다.")