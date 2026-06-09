import streamlit as st
import pandas as pd
st.title("Salary Prediction App")
data = pd.read_csv("salary_data.csv")
print(data)
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
X = data[["Experience"]]
y = data[["salary"]]
print(X)
print(y)
X_train, X_test ,y_train, y_test = train_test_split(X,y,test_size = 0.2, random_state= 42)
model = LinearRegression()
model.fit(X_train,y_train)
experience = st.number_input("Enter a experience:",min_value = 0)
if st.button("predicted salary"):
    result = model.predict([[experience]])
    salary = float(result[0][0])
    st.success(f"predicted salary: $ {salary:,.0f}")
    st.write(result)
    st.write(type(result))