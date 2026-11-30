import csv
import io
import pandas as pd
import streamlit as st
from student_analyzer import analyze, ranking, SUBJECTS

st.set_page_config(page_title='Smart Student Performance Analyzer', page_icon='🎓', layout='wide')
st.title('🎓 Smart Student Performance Analyzer')
st.caption('Bennett University • Python Mini Project • 2026CSAE100')
columns = ['Name', *SUBJECTS, 'Total', 'Percentage', 'Grade', 'Status']
if 'rows' not in st.session_state:
    st.session_state.rows = []
with st.sidebar:
    st.header('Student entry')
    with st.form('entry', clear_on_submit=True):
        name = st.text_input('Student name')
        marks = [st.number_input(s, min_value=0, max_value=100, step=1) for s in SUBJECTS]
        submitted = st.form_submit_button('Analyze & add student', type='primary')
    if submitted:
        try:
            st.session_state.rows.append(analyze(name, marks))
            st.success('Student added successfully.')
        except ValueError as e:
            st.error(str(e))
    if st.button('Load sample data'):
        st.session_state.rows = [analyze('Aarav', [90,80,85]), analyze('Riya',[70,65,75]), analyze('Dev',[35,75,60])]
    if st.button('Clear all records'):
        st.session_state.rows = []
    st.divider()
    st.write('**Project team**')
    st.write('Gagan Malviya — S26CSEU2760')
    st.write('Krishav Gupta — S26CSEU2761')
rows = ranking(st.session_state.rows)
if not rows:
    st.info('Add a student using the sidebar or load sample data to explore the dashboard.')
else:
    df = pd.DataFrame(rows, columns=columns)
    a,b,c,d = st.columns(4)
    a.metric('Students',len(rows))
    b.metric('Class average',f"{df['Percentage'].mean():.2f}%")
    c.metric('Pass rate',f"{(df['Status']=='Pass').mean()*100:.1f}%")
    d.metric('Top scorer',rows[0][0])
    st.subheader('Student leaderboard')
    df.index = range(1,len(df)+1)
    df.index.name = 'Rank'
    st.dataframe(df, use_container_width=True)
    left,right = st.columns(2)
    with left:
        st.subheader('Subject averages / 100')
        st.bar_chart(df[SUBJECTS].mean())
    with right:
        st.subheader('Pass / fail distribution')
        st.bar_chart(df['Status'].value_counts())
    st.download_button('Download CSV report',df.to_csv(index=False),'student_report.csv','text/csv',type='primary')
st.divider()
st.caption('Grading: A ≥ 80%, B ≥ 60%, C ≥ 40%; any subject below 40 results in F / Fail. Ranking uses total marks. Records remain in the current session until downloaded.')
