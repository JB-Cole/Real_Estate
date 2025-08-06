# Real Estate Price Predictor

This is a Streamlit web application designed to predict real estate prices using a RandomForestRegressor model. The app allows users to upload a CSV file containing property data and provides predictions based on precomputed features.

## Features
- Upload a CSV file with property data.
- Display a preview of the raw data.
- Generate price predictions using a pre-trained or dynamically trained model.
- Show performance metrics (MSE and MAE) when training a new model.

## Requirements
The project requires the following Python packages:
- `pandas>=1.5.3`
- `scikit-learn>=1.2.2`
- `streamlit>=1.34.0`
- `joblib`

Install the dependencies using the provided `requirements.txt` file:
```bash
pip install -r requirements.txt
```

## Project Structure
- `app/`: Contains the main application file (`streamlit_app.py`).
- `src/`: Directory for source code.
  - `data_cleaning.py`: Handles data cleaning and preprocessing.
  - `feature_engineering.py`: Contains feature engineering logic (currently optional).
  - `model.py`: Defines the model training function.
- `data/`: Directory for sample data files (e.g., `cleaned_df.csv`).
- `logs/`: Directory for log files (e.g., `app.log`).
- `model.pkl`: Pre-trained model file (generated after training).
- `requirements.txt`: Lists project dependencies.

## Setup
1. **Clone the Repository**:
   Create a local copy of the project (if applicable).

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the Environment**:
   - On Windows: `venv\Scripts\activate`
   - On macOS/Linux: `source venv/bin/activate`

4. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Prepare Data**:
   - Ensure you have a CSV file with columns: `price`, `Price_per_sqft`, `popular`, `property_age`, `recession`, and any `property_type` dummy variables.
   - Place sample data in the `data/` folder (e.g., `cleaned_df.csv`).

6. **Run the Application**:
   Navigate to the `app` directory and run:
   ```bash
   streamlit run streamlit_app.py
   ```

## Usage
1. Open the app in your browser (default URL: `http://localhost:8501`).
2. Upload a CSV file with the required columns.
3. View the raw data preview and predicted prices.
4. If no pre-trained model exists, the app will train a new model and display MSE and MAE.

## Logging
Logs are saved to `logs/app.log` with timestamps, including training errors and performance metrics.

## Notes
- The app assumes the uploaded dataset includes precomputed features (`Price_per_sqft`, `popular`, `property_age`, `recession`). Feature engineering is currently disabled.
- Ensure column names match the expected format (e.g., `price` with lowercase).

## Contributing
Feel free to fork the repository and submit pull requests for improvements or bug fixes.

## License
[Add license information here if applicable, e.g., MIT License]