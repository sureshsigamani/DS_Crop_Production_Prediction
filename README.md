DS Crop Production Prediction

This project predicts crop production using agricultural FAOSTAT-style data.

Files:

pivot_data.py  
Converts raw FAOSTAT data into cleaned CSV format.

train_model.py  
Trains regression model to predict Production.

app.py  
Streamlit application to predict crop production based on:
- Year
- Area Harvested
- Yield

Pipeline:

Excel → Pivot → Cleaned CSV → ML Model → Streamlit

How to Run:

python pivot_data.py  
python train_model.py  
python -m streamlit run app.py

Model:

Linear Regression

Output:

Predicted crop production in tons.
