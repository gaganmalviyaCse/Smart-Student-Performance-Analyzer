import csv
import io
import pandas as pd
import streamlit as st
from student_analyzer import analyze, ranking, SUBJECTS

st.set_page_config(page_title='Smart Student Performance Analyzer', page_icon='🎓', layout='wide')
st.markdown("""<style>
.stApp {background: #0b1120; color:#e2e8f0;}
[data-testid="stSidebar"] {background:#111a2e; border-right:1px solid #293550;}
[data-testid="stHeader"] {background:transparent;}
[data-testid="stMetric"] {background:linear-gradient(135deg,#18243c,#202044);border:1px solid #354368;border-radius:18px;padding:20px;}
[data-testid="stMetricValue"] {color:#c4b5fd;}
[data-testid="stMetricLabel"] {color:#cbd5e1;}
.stButton button,.stDownloadButton button,.stFormSubmitButton button {border-radius:12px;font-weight:600;}
button[kind="primary"] {background:linear-gradient(100deg,#6d28d9,#4338ca);color:white;border:0;}
h1,h2,h3,p,label {color:#e2e8f0;}
.hero {background:linear-gradient(115deg,#312e81,#172554 65%,#0f172a);border:1px solid #51499a;border-radius:24px;padding:32px;margin-bottom:28px;}
.hero small {color:#c4b5fd;letter-spacing:2px;font-weight:700;}
.hero h1 {font-size:2.2rem;margin:12px 0;color:white;}
.hero p {color:#cbd5e1;margin:0;}
</style>
<div class="hero"><small>BENNETT UNIVERSITY &nbsp; / &nbsp; PYTHON MINI PROJECT</small><h1>🎓 Smart Student Performance Analyzer</h1><p>Academic insights, intelligent grading and student rankings in one dashboard.</p></div>""", unsafe_allow_html=True)
st.caption('Academic analytics • 2026CSAE100')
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
    def grade_color(value):
        return 'color: #34d399; font-weight: bold' if value in ('A','B','C','Pass') else 'color: #fb7185; font-weight: bold'
    st.dataframe(df.style.applymap(grade_color, subset=['Grade','Status']), use_container_width=True)
    left,right = st.columns(2)
    with left:
        st.subheader('Subject averages / 100')
        st.bar_chart(df[SUBJECTS].mean(), color="#a78bfa")
    with right:
        st.subheader('Pass / fail distribution')
        import altair as alt
        counts = df['Status'].value_counts().rename_axis('Status').reset_index(name='Students')
        donut = alt.Chart(counts).mark_arc(innerRadius=65, outerRadius=105).encode(
            theta='Students:Q',
            color=alt.Color('Status:N', scale=alt.Scale(domain=['Pass','Fail'], range=['#34d399','#fb7185'])),
            tooltip=['Status:N','Students:Q']
        ).properties(height=280)
        st.altair_chart(donut, use_container_width=True)
    st.download_button('Download CSV report',df.to_csv(index=False),'student_report.csv','text/csv',type='primary')
st.divider()
st.caption('Grading: A ≥ 80%, B ≥ 60%, C ≥ 40%; any subject below 40 results in F / Fail. Ranking uses total marks. Records remain in the current session until downloaded.')
