

import streamlit as st 


st.title("Calculate the surface of square/rectangle")
st.write ("Enter your dimensions below to calculate the surface of a square or rectangle.")

#Create input fields


length = st.number_input("Enter the length in (m) : ", min_value=0.0)
width = st.number_input("Enter the width in (m) : ", min_value=0.0)

# calculate button

if st.button("Calculate"):
    
    surface = length * width
    st.success(f"The surface of the area is: **{surface}** (m²)")



# 1.2 Calculate the perimeter of square/rectangle#

st.title("The perimeter of square/rectangle")
st.write(" Enter your dimensions below to calculate the perimeter of a square or rectangle.")



length = st.number_input("Enter the l1 in (m) : ", min_value=0.0)
width = st.number_input("Enter the l2 in (m) : ", min_value=0.0)

if st.button("Calculation"):
        
    perimeter = (length + width) * 2
    st.success(f"The perimeter of the area is: **{perimeter}** (m)")
    


# 2 Calculate the surface of triangle#

st.title("Calculate the surface of triangle")
st.write("Enter your base(dimension) and height below to calculate the surface of a triangle.")

length = st.number_input("Enter the base in (m) :", min_value=0.0)
width = st.number_input("Enter the height in (m) :", min_value=0.0)

if st.button("Calculate the surface of triangle"):
    
    surface_2 = (length * width) / 2
    st.success(f"The surface of the triangle is: **{surface_2}** (m²)")
    
    
# 3 Calculate the surface of losange#

st.title("Calculate the surface of losange")
st.write("Enter your base(dimension) and height below to calculate the surface of a losange.")

length = st.number_input("Enter the base in (m) : ")
width = st.number_input("Enter the height in (m) : ")

if st.button("Calcul the surface of losange"):
    
    surface_3 = (length * width)
    st.success(f"The surface of the losange is: **{surface_3}** (m²)") 

# 3.1 Calculate the perimeter of losange#

st.title("Calculate the perimeter of losange")
st.write("Enter your side below to calculate the perimeter of a losange.")

length = st.number_input("Enter the side in (m) : ", min_value = 0.0)

if st.button("calculate the perimeter of losange"):
    
    perimeter_2 = length * 4
    st.success(f"The perimeter of the losange is : **{perimeter_2}** (m)")


# 4. Calculate the area of parallelogram #

import math
import streamlit as st

st.title("Area of parallelogram")
st.write("Enter your measurements below to calculate the area of a parallelogram.")

length = st.number_input("Enter the base in (m)", min_value = 0.0)
width = st.number_input("Enter the height in (m)", min_value = 0.0)

if st.button("Calculate the area of parallelogram"):
    surface_4 = length * width
    rounded_up = math.ceil(surface_4)
    st.success(f"The area of the parallelogram is: **{rounded_up}** (m²)")


# 5. Calculate the perimeter of parallelogram #

import math
import streamlit as st

st.title("Parallelogram perimeter")
st.write("Enter your measurements.")

length = st.number_input("Enter the base in (m)", min_value = 0.0)
width = st.number_input("Enter the side in (m)", min_value = 0.0)

if st.button("Calculate the perimeter of parallelogram"):

    perimeter_3 = (length + width) * 2
    rounded_up_2 = math.ceil(perimeter_3)   
    st.success(f"The perimeter of the parallelogram is equal to : **{rounded_up_2}** (m)")






