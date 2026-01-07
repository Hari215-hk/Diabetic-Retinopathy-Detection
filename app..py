import streamlit as st
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array
import numpy as np
from PIL import Image
from report import arr
from smtp import gmail_transfer
from sql import insertRow,isExist,updateRow,getReport
from api import compare_reports

options = ['Male', 'Female']

st.title('Diabetic Retinopathy Detection')
st.write('This is a web app to classify Diabetic Retinopathy using a CNN model.')

name = st.text_input("Enter your name:")
age = st.text_input("Enter your age:")
gender = st.selectbox("Select your Gender", options)
email = st.text_input("Enter your email:")
file_up = st.file_uploader("Upload an image", type=["jpg", "png", "jpeg"])

print(name)
details = f'''
Name: {name} \n
Age: {age} \n
Gender : {gender}\n
'''

def preprocess_image(image, target_size):
    image = image.resize(target_size)
    image = img_to_array(image)  
    image = image / 255.0      
    image = np.expand_dims(image, axis=0) 
    return image

def predict(image, model):
    processed_image = preprocess_image(image, target_size=(299, 299))
    prediction = model.predict(processed_image)
    label = np.argmax(prediction, axis=1)[0]
    confidence = np.max(prediction)
    return label, confidence

if file_up is not None: 
    model = load_model("model.h5") 
    image = Image.open(file_up) 
    
    st.image(image, caption='Uploaded Image.', use_container_width=True)
    
    index = ['No diabetic retinopathy','Mild DR','Moderate DR','Severe DR','Proliferative DR']
    try:
        label, confidence = predict(image, model)
        st.write(f"Prediction: :green[{index[label]}]")
        data = f"{details} \n {arr[label]}"

        if isExist(email):
            print('Exist')
            report1,visits = getReport(email)
            print(f"Current Report: {report1}, Visits: {visits}")
            print('--------------------------------------------------------------------------------------------------------------------')
            data = compare_reports(data,report1)
            print(f"New Report Data: {data}")
            
            updateRow(email,visits,data)
        else:
            print('not Exist')
            insertRow(name,age,email,data)

        gmail_transfer(email,name,data)

        
    except Exception as e:
        st.write("An error occurred during prediction:")
        st.error(e)