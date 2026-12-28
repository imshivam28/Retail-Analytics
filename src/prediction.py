
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error
)


def prepare_sales_data(df):

    monthly = df.set_index(
        "order_date"
    ).resample("MS").agg(
        sales=("total_revenue", "sum"),
        marketing_cost=("marketing_cost", "sum")
    ).reset_index()

   
    monthly["month"] = monthly["order_date"].dt.month

    monthly["year"] = monthly["order_date"].dt.year

    
    monthly["time_index"] = range(len(monthly))

   
    monthly["previous_sales"] = monthly["sales"].shift(1)

    monthly = monthly.dropna().reset_index(drop=True)

    return monthly


def train_models(df):

    data = prepare_sales_data(df)

    features = [
        "month",
        "year",
        "time_index",
        "marketing_cost",
        "previous_sales"
    ]

    X = data[features]

    y = data["sales"]

  
    split = int(len(data) * 0.8)

    X_train = X.iloc[:split]
    X_test = X.iloc[split:]

    y_train = y.iloc[:split]
    y_test = y.iloc[split:]

    linear_model = LinearRegression()

    linear_model.fit(
        X_train,
        y_train
    )

    linear_predictions = linear_model.predict(X_test)

    random_model = RandomForestRegressor(
        n_estimators=200,
        random_state=42,
        min_samples_leaf=2
    )

    random_model.fit(
        X_train,
        y_train
    )

    random_predictions = random_model.predict(X_test)

    linear_mae = mean_absolute_error(
        y_test,
        linear_predictions
    )

    linear_rmse = np.sqrt(
        mean_squared_error(
            y_test,
            linear_predictions
        )
    )

    random_mae = mean_absolute_error(
        y_test,
        random_predictions
    )

    random_rmse = np.sqrt(
        mean_squared_error(
            y_test,
            random_predictions
        )
    )

    print("\n========== MODEL PERFORMANCE ==========")

    print("\nLinear Regression")

    print("MAE:", round(linear_mae, 2))

    print("RMSE:", round(linear_rmse, 2))

    print("\nRandom Forest Regression")

    print("MAE:", round(random_mae, 2))

    print("RMSE:", round(random_rmse, 2))

    if linear_rmse <= random_rmse:

        best_model_name = "Linear Regression"

        best_predictions = linear_predictions

    else:

        best_model_name = "Random Forest"

        best_predictions = random_predictions

    print("\nBest Model:", best_model_name)

  
    plt.figure(figsize=(10, 5))

    plt.plot(
        data["order_date"].iloc[split:],
        y_test.values,
        marker="o",
        label="Actual Sales"
    )

    plt.plot(
        data["order_date"].iloc[split:],
        best_predictions,
        marker="o",
        label="Predicted Sales"
    )

    plt.title("Actual vs Predicted Sales")

    plt.xlabel("Month")

    plt.ylabel("Sales Revenue")
     
    ax = plt.gca()

    ax.xaxis.set_major_formatter(
    mdates.DateFormatter("%b-%Y")
)

    ax.xaxis.set_major_locator(
    mdates.MonthLocator(interval=1))
     
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        "outputs/sales_prediction.png",
        dpi=150
    )

    plt.close()

    results = pd.DataFrame({

        "month": data["order_date"].iloc[split:].values,

        "actual_sales": y_test.values.round(2),

        "predicted_sales": best_predictions.round(2)

    })

    results.to_csv(
        "outputs/prediction_results.csv",
        index=False
    )

    print("\nPrediction results saved successfully!")

    return results
