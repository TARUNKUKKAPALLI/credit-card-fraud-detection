import pandas as pd
import streamlit as st
import numpy as np
import pickle
st.write("hello")
loaded_model=pickle.load(open('C:/Users/srini/Downloads/trained_model.sav','rb'))
def detection(new_instance):
    new_instance=np.array(new_instance)
    instance=loaded_model.predict(new_instance)
    st.write(instance)
    if(int(instance)==0):
        st.write("legit transcation")
    else:
        st.write("fraud transcation")
st.title("credit_card_fraud_detection")
time=st.text_input("time")
v1=st.text_input("v1")
v2=st.text_input("v2")
v3=st.text_input("v3")
v4=st.text_input("v4")
v5=st.text_input("v5")
v6=st.text_input("v6")
v7=st.text_input("v7")
v8=st.text_input("v8")
v9=st.text_input("v9")
v10=st.text_input("v10")
v11=st.text_input("v11")
v12=st.text_input("v12")
v13=st.text_input("v13")
v14=st.text_input("v14")
v15=st.text_input("v15")
v16=st.text_input("v16")
v17=st.text_input("v17")
v18=st.text_input("v18")
v19=st.text_input("v19")
v20=st.text_input("v20")
v21=st.text_input("v21")
v22=st.text_input("v22")
v23=st.text_input("v23")
v24=st.text_input("v24")
v25=st.text_input("v25")
v26=st.text_input("v26")
v27=st.text_input("v27")
v28=st.text_input("v28")
amount=st.text_input("amount")
if(st.button('fraud detection')):
    detection([[float(time),float(v1),float(v2),float(v3),float(v4),float(v5),float(v6),float(v7),float(v8),float(v9),float(v10),float(v11),float(v12),float(v13),float(v14),float(v15),float(v16),float(v17),float(v18),float(v19),float(v20),float(v21),float(v22),float(v23),float(v24),float(v25),float(v26),float(v27),float(v28),float(amount)]])

