# Milestone 6: Streamlit Frontend UI
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from milestone3.ai_integration_ibm import generate_quiz_with_ibm
from milestone4.google_classroom_sync import list_courses_simulated
from milestone5.pinecone_integration import upsert_vector_simulated
st.set_page_config(page_title='EduTutor AI', layout='wide')
st.title('EduTutor AI - Personalized Learning Dashboard')
uploaded = st.file_uploader('Upload dataset (CSV)', type=['csv'])
if uploaded is not None:
    df = pd.read_csv(uploaded)
    st.sidebar.header('Dataset Info')
    st.sidebar.write(df.shape)
    st.subheader('Preview data')
    st.dataframe(df.head())
    # basic preprocessing
    num_cols = df.select_dtypes(include=['number']).columns.tolist()
    if num_cols:
        scaler = MinMaxScaler()
        df[num_cols] = scaler.fit_transform(df[num_cols])
    st.subheader('Actions')
    sid = st.selectbox('Select student id', df['student_id'].tolist())
    st.write('Selected:', sid)
    topic = st.text_input('Topic for quiz generation', 'Functions in Python')
    if st.button('Generate Quiz'):
        quiz = generate_quiz_with_ibm(topic, n_questions=5)
        for q in quiz:
            st.write(q)
    if st.button('Sync Courses (Simulated)'):
        courses = list_courses_simulated()
        st.write(courses)
    if st.button('Store Embedding (Simulated)'):
        row = df[df['student_id']==sid].iloc[0]
        vec = row.select_dtypes(include=['number']).values.tolist()[:4]
        upsert_vector_simulated('edututor-ai', sid, vec)
else:
    st.info('Please upload dataset file to begin.')
