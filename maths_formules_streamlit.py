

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



l1 = st.number_input("Enter the l1 in (m) : ", min_value=0.0)
l2 = st.number_input("Enter the l2 in (m) : ", min_value=0.0)

if st.button("Calculation"):
        
    perimeter = (l1 + l2) * 2
    st.success(f"The perimeter of the area is: **{perimeter}** (m)")
    


# 2 Calculate the surface of triangle#

st.title("Calculate the surface of triangle")
st.write("Enter your base(dimension) and height below to calculate the surface of a triangle.")

lb = st.number_input("Enter the base in (m) :", min_value=0.0)
lh = st.number_input("Enter the height in (m) :", min_value=0.0)

if st.button("Calculate the surface of triangle"):
    
    surface_2 = (lb * lh) / 2
    st.success(f"The surface of the triangle is: **{surface_2}** (m²)")
    
    
# 3 Calculate the surface of losange#

st.title("Calculate the surface of losange")
st.write("Enter your base(dimension) and height below to calculate the surface of a losange.")

b = st.number_input("Enter the base in (m) : ")
h = st.number_input("Enter the height in (m) : ")

if st.button("Calcul the surface of losange"):
    
    surface_3 = (b * h)
    st.success(f"The surface of the losange is: **{surface_3}** (m²)") 

# 3.1 Calculate the perimeter of losange#

st.title("Calculate the perimeter of losange")
st.write("Enter your side below to calculate the perimeter of a losange.")

side = st.number_input("Enter the side in (m) : ", min_value = 0.0)

if st.button("calculate the perimeter of losange"):
    
    perimeter_2 = side * 4
    st.success(f"The perimeter of the losange is : **{perimeter_2}** (m)")


# 4. Calculate the area of parallelogram #

import math
import streamlit as st

st.title("Area of parallelogram")
st.write("Enter your measurements below to calculate the area of a parallelogram.")

b2 = st.number_input("Enter the base in (m)", min_value = 0.0)
h2 = st.number_input("Enter the height in (m)", min_value = 0.0)

if st.button("Calculate the area of parallelogram"):
    surface_4 = b2 * h2
    rounded_up = math.ceil(surface_4)
    st.success(f"The area of the parallelogram is: **{rounded_up}** (m²)")


# 5. Calculate the perimeter of parallelogram #

#st.title("Perimeter of parallelogram")
#st.write("Enter your measurements to calculate the perimeter of a parallelogram.")

#b3_1 = st.number_input("Enter the base in (m)", min_value = 0.0)
#s3_1 = st.number_input("Enter the side in (m)", min_value = 0.0)

#if st.button("Calculate the perimeter of parallelogram"):

    #perimeter_3 = (b3_1 + s3_1) * 2
    #rounded_up = math.ceil(perimeter_3)   
    #st.success(f"The perimeter of the parallelogram is equal to : **{rounded_up}** (m)")






