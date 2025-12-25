import streamlit as st
import pickle
model = pickle.load(open("harm_model.pkl","rb"))
vectorizer = pickle.load(open("vectorizer.pkl","rb"))
st.set_page_config(page_title="Harmful Message Detection",layout = "centered")
st.title("Harmful message Detection")
st.write("Logistic Regression + NLP")
text = st.text_area("Enter Message to analyze")
if st.button("analyze"):
    vec = vectorizer.transform([text])
    probb = model.predict_proba(vec)[0][1]
    prediction = model.predict(vec)[0]
    st.metric("Threat Probability",f"{probb:.2f}")

    if prediction ==1:
        st.error("Harmful message detected")
    else:
        st.success("no harmful message detected")