import logging
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error

logging.basicConfig(filename="logs/app.log", level=logging.INFO)

def train_model(df, target_col="price"):
    try:
        # Log available columns for debugging
        logging.info(f"Available columns in DataFrame: {df.columns.tolist()}")
        
        # Verify target column exists
        if target_col not in df.columns:
            raise KeyError(f"Target column '{target_col}' not found in DataFrame. Available columns: {df.columns.tolist()}")
        
        X = df.drop(columns=[target_col])
        y = df[target_col]
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        model = RandomForestRegressor(random_state=42)
        model.fit(X_train, y_train)
        joblib.dump(model, "model.pkl")
        logging.info("Model trained and saved to model.pkl")

        preds = model.predict(X_test)
        mse = mean_squared_error(y_test, preds)
        mae = mean_absolute_error(y_test, preds)
        logging.info(f"Model MSE: {mse}")
        logging.info(f"Model MAE: {mae}")
        return model, mse, mae
    except Exception as e:
        logging.error(f"Model training error: {e}")
        raise