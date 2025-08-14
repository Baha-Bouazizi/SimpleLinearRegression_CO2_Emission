import streamlit as st
import pandas as pd
import pickle
with open('regressor.pkl', 'rb') as f:
    model = pickle.load(f)

st.title('Co2 Emission Prediction')

st.write('Enter the Engine sizeto predict the Co2 emission')

engine_size = st.number_input('Engine Size', min_value=0, max_value=10000, value=1000)
if st.button('Predict CO2 Emission'):
    predicted_co2 = model.predict([[engine_size]])
    st.write(f'The predicted CO2 emission is: {predicted_co2[0]:.2f} g/km')











