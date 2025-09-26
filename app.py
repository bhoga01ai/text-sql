from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import sqlite3
from langchain_google_genai import ChatGoogleGenerativeAI # type: ignore

llm =  ChatGoogleGenerativeAI(model="gemini-2.0-flash",temperature=0.5)

st.title("Hello, I am your AI companion and I can Answer all your SQL questions on STUDENT table")
question=st.text_input("Type your prompt")
submit=st.button("Submit")

prompt = [
"""
You are an expert in converting English questions to SQL code! The SQL database has the table name STUDENT and has the following columns - name, class, section, and marks.
\n\nFor example,\nExample 1 - How many students are present in Data Sciece class?, the SQL command will be something like this\n  SELECT COUNT(*) FROM student WHERE class = 'Data Science';\n
\n\nExample 2 - Number of Students who scored more than 90?\n SELECT COUNT(*) FROM student WHERE marks > 90;\n
\n\nExample 3 - \n SELECT name FROM student WHERE marks = (SELECT MAX(marks) FROM student);\n
\n\n also sql code should not have ``` at the beginning or end and also sql word in the output 
"""
  ]

if question and submit:
    prompt=prompt[0] + '\n' + question
    response= llm.invoke(prompt)
    sql=response.content
    print(sql)
    st.write(sql)
    conn = sqlite3.connect("STUDENT.db")
    cursor=conn.cursor()
    data=cursor.execute(sql)
    context=''
    for row in data:
        print(row)
        # Safely handle row data by converting the entire row to string
        context = context + " " + " ".join(str(item) for item in row)
    print(context)
    prompt2 ="""
    can you answer the question based on context below
    question:{question}
    context:{data}
    """.format(question=question,data=context)
    print(prompt2)
    response=llm.invoke(prompt2)
    st.write(response.content)
    # n=0
    # for row in data:
    #     print(row)
    #     n+=1
    #     if n==1:
    #         st.header("Generated SQL QUERY:")
    #         st.write(sql)
    #     if n==1:
    #         st.header("Answer for the input question:")
    #     st.write(row)