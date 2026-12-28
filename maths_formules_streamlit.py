

"""
    streamlit.errors.StreamlitDuplicateElementId: There are multiple `number_input` elements with the same auto-generated ID. 
    When this element is created, it is assigned an internal ID based on the element type and provided parameters. 
    Multiple elements with the same type and parameters will cause this error.

    To fix this error, please pass a unique `key` argument to the `number_input` element. 
    

Python
    
import streamlit as st

# Without keys, these would conflict because they have the same label and parameters

age_user = st.number_input("Enter age", min_value=0, key="age_user")
age_spouse = st.number_input("Enter age", min_value=0, key="age_spouse")

"""







import streamlit as st 
import math



## Merry Xmas Tree Animation ##
import random
import time
import streamlit as st

st.title("🎄 Animated Holiday Tree")

run_animation = st.toggle("Turn on the lights! ✨", value=True)
tree_placeholder = st.empty()


def build_tree(twinkle=True):
    lights = ["🔴", "🟡", "🔵", "⚪", "🟢"]
    tree_lines = ["⭐"]  # Star at the top

    for layer in range(3):
        for i in range(layer + 1, layer + 5):
            row = ""
            for _ in range(2 * i - 1):
                if twinkle and random.random() < 0.25:
                    row += random.choice(lights)
                else:
                    row += "🟩"
            tree_lines.append(row)

    for _ in range(2):
        tree_lines.append("🟫🟫")

    # Join with HTML line breaks and center the entire block
    tree_html = "<br>".join(tree_lines)
    return f"""
    <div style="text-align: center; font-size: 20px; line-height: 1.2;">
        {tree_html}
    </div>
    """


if run_animation:
    st.snow()
st.success("Merry Xmas!")

while run_animation:
    tree_placeholder.markdown(build_tree(twinkle=True), unsafe_allow_html=True)
    time.sleep(0.5)

if not run_animation:
    tree_placeholder.markdown(build_tree(twinkle=False), unsafe_allow_html=True)








# 1. Calculate the surface of square/rectangle #


st.title("Calculate the surface of square/rectangle")
st.write ("Enter your dimensions below to calculate the surface of a square or rectangle.")

#Create input fields


length = st.number_input("Enter the length in (m) : ", min_value=0.0, key = "length")
width = st.number_input("Enter the width in (m) : ", min_value=0.0, key = "width")

# calculate button

if st.button("Calculate"):
    
    surface = length * width
    st.success(f"The surface of the area is: **{surface}** (m²)")



# 1.2 Calculate the perimeter of square/rectangle#

st.title("The perimeter of square/rectangle")
st.write(" Enter your dimensions below to calculate the perimeter of a square or rectangle.")



l1 = st.number_input("Enter the l1 in (m) : ", min_value=0.0, key = "l1")
l2 = st.number_input("Enter the l2 in (m) : ", min_value=0.0, key = "l2")

if st.button("Calculation"):
        
    perimeter = (l1+ l2) * 2
    st.success(f"The perimeter of the area is: **{perimeter}** (m)")
    


# 2 Calculate the surface of triangle#

st.title("Calculate the surface of triangle")
st.write("Enter your base(dimension) and height below to calculate the surface of a triangle.")

b = st.number_input("Enter the base in (m) :", min_value=0.0, key = "b")
h = st.number_input("Enter the height in (m) :", min_value=0.0, key = "h")

if st.button("Calculate the surface of triangle"):
    
    surface_2 = (b * h) / 2
    st.success(f"The surface of the triangle is: **{surface_2}** (m²)")
    
    
# 3 Calculate the surface of losange#

st.title("Calculate the surface of losange")
st.write("Enter your base(dimension) and height below to calculate the surface of a losange.")

l3 = st.number_input("Enter the base in (m) : ", min_value=0.0, key = "l3")
l4 = st.number_input("Enter the height in (m) : ", min_value=0.0, key = "l4")

if st.button("Calculate the surface of losange"):
    
    surface_3 = (l3 * l4)
    st.success(f"The surface of the losange is: **{surface_3}** (m²)") 

# 3.1 Calculate the perimeter of losange#

st.title("Calculate the perimeter of losange")
st.write("Enter your side below to calculate the perimeter of a losange.")

side = st.number_input("Enter the side in (m) : ", min_value = 0.0, key = "side")

if st.button("calculate the perimeter of losange"):
    
    perimeter_2 = side * 4
    st.success(f"The perimeter of the losange is : **{perimeter_2}** (m)")


# 4. Calculate the area of parallelogram #

import math
import streamlit as st

st.title("Area of parallelogram")
st.write("Enter your measurements below to calculate the area of a parallelogram.")

l5 = st.number_input("Enter the base in (m)", min_value = 0.0, key = "l5")
l6 = st.number_input("Enter the height in (m)", min_value = 0.0, key = "l6")

if st.button("Calculate the area of parallelogram"):
    surface_4 = l5 * l6
    rounded_up = math.ceil(surface_4)
    st.success(f"The area of the parallelogram is: **{rounded_up}** (m²)")


# 5. Calculate the perimeter of parallelogram #

import math
import streamlit as st

st.title("Parallelogram perimeter")
st.write("Enter your measurements.")

l7 = st.number_input("Enter the base in (m)", min_value = 0.0, key = "l7")
l8 = st.number_input("Enter the side in (m)", min_value = 0.0, key = "l8")

if st.button("Calculate the perimeter of parallelogram"):

    perimeter_3 = (l7 + l8) * 2
    rounded_up_ = math.ceil(perimeter_3)   
    st.success(f"The perimeter of the parallelogram is equal to : **{rounded_up_}** (m)")
    
    

# 6. Calculate the trapeze area #

st.title("Trapeze area")
st.write("Enter your measurements below to calculate the area of a trapeze.")

tall_base = st.number_input("Enter the tall base in (m) : ", min_value = 0.0, key = "tall_base")
small_base = st.number_input("Enter the small base in (m) : ", min_value = 0.0, key = "small_base")
hight = st.number_input("Enter the height in (m) : ", min_value = 0.0, key = "hight") 

if st.button("Calculate the area of trapeze"):
    surface_5 = ((tall_base + small_base)/2) * hight
    rounded_up = math.ceil(surface_5)
    st.success(f"the trapeze area is equal to : **{rounded_up}** (m²)")
    
    

# 7.  Calculate the perimeter of trapeze#

st.title("Trapeze perimeter")
st.write("Enter your measurements below to calculate the perimeter of a trapeze.")

side_1 = st.number_input("Enter the side_1 in (m) : ", min_value = 0.0, key = "side_1")
side_2 = st.number_input("Enter the side_2 in (m) : ", min_value = 0.0, key = "side_2")
side_3 = st.number_input("Enter the side_3 in (m) : ", min_value = 0.0, key = "side_3")
side_4 = st.number_input("Enter the side_4 in (m) : ", min_value = 0.0, key = "side_4")

if st.button("Calculate the perimeter of trapeze"):
    perimeter_4 = side_1 + side_2 + side_3 + side_4
    rounded_up = math.ceil(perimeter_4)
    st.success(f" The trapeze perimeter is equal to: **{rounded_up}** (m)")
    

# 8. Calculate the area of rectangle triangle#

st.title("Calculate the triangle rectangle area")
st.write("Input your measurements below to calculate the triangle rectangle area.")

adjascent_side = st.number_input("Enter the adjascent side_ in (m) : ", min_value =  0.0, key = "adjascent_side" )
opposite_side = st.number_input("Enter the opposite side_ in (m) : ", min_value = 0.0, key = "opposite_side")

if st.button("Calculate the triangle rectangle area"):
    
    formule_hypo = ((adjascent_side**2) + (opposite_side**2)) ** 0.5
    rounded_up = math.ceil(formule_hypo)
    st.success(f"The triangle rectangle area is equal exactly to :  **{formule_hypo}** (m²)")
    st.success(f"Surrounded to :  **{rounded_up}** (m²)")


# 9. Calculate the volume of a cube#

st.title("Calculate the volume of a cube")
st.write("Input your measurements below to calculate the volume of a cube.")

side_a = st.number_input("Enter the side_a in (m) : ", min_value = 0.0, key = "side_a")
side_b = st.number_input("Enter the side b in (m) : ", min_value = 0.0, key = "side_b")
side_c = st.number_input("Enter the side c in (m) : ", min_value = 0.0, key = "side_c")

if st.button("Calculate the volume of a cube"):
    
    cube_volume = side_a * side_b * side_c
    rounded_up = math.ceil(cube_volume)
    st.success(f"The volume of the cube is equal to : **{cube_volume}** (m³)")
    st.success(f"The volume of the cube is equal to : **{rounded_up}** (m³)")


# 10. Calculate the volume of a cylinder#

st.title("Calculate the volume of a cylinder")
st.write("Input your measurements below to calculate the volume of a cylinder.")

pi = math.pi
radius_1 =st.number_input("Enter the radius in (m): ", min_value = 0.0, key = "radius_1")
height_1 = st.number_input("Enter the height in (m): ", min_value = 0.0, key = "height_1")

if st.button("Calculate the volume of a cylinder"):

    volume_cylinder = pi * (radius_1 ** 2) * height_1
    rounded_up = math.ceil(volume_cylinder)
    st.success(f"The volume ot the cylinder is equal to : **{volume_cylinder}** (m³)")
    st.success(f"Surrounded to : **{rounded_up}** (m³)")  

# 11. Calculate the volume of a hollow cylinder#

st.title("Calculate the volume of a hollow cylinder")
st.write("Input your measurements below to calculate the volume of a cylinder.")

pi = math.pi
radius_ext = st.number_input("Enter the external radius in (m): ", min_value = 0.0, key = "radius_ext")
radius_int = st.number_input("Enter the internal radius in (m): ", min_value = 0.0, key = "radius_int")
height = st.number_input("Enter the height in (m): ", min_value = 0.0, key = "height")

if st.button("Calculate the volume of a hollow cylinder"):
    
    volume_cylindre_creux = pi * height * (radius_ext ** 2 - radius_int ** 2)
    rounded_up = math.ceil(volume_cylindre_creux)
    st.success(f"The volume of the hollow cylinder is equal to : **{volume_cylindre_creux}** (m³)")
    st.success(f"Surrounded to : **{rounded_up}** (m³)")
    
# 12. Calculathe the pyramid's volume #

st.title("Calculate the volume of a pyramid")
st.write("Input your measurements below to calculate the volume of a pyramid.")

base_3 = st.number_input("Enter the base in (m):", min_value = 0.0, key = "base_3")
height_3 = st.number_input("Enter the height in (m):", min_value = 0.0, key = "height_3")

if st.button("Calculate the volume of a pyramid"): 
    pyramid_volume = (base_3 * height_3) / 3
    rounded_up = math.ceil(pyramid_volume)
    st.success(f"The volume of the pyramid is equal to : **{pyramid_volume}** (m³)")
    st.success(f"Surrounded to : **{rounded_up}** (m³)")
    

# 13. Sphere volume #

st.title("Calculate the volume of a sphere")
st.write("Input your measurements below to calculate the volume of a sphere.")

pi = math.pi
radius_4 = st.number_input("Enter the radius in (m):", min_value = 0.0, key = "radius_4")

if st.button("Calculate the volume of a sphere"):
    sphere_volume = (4/3) * pi * (radius_4 ** 3)
    rounded_up = math.ceil(sphere_volume)
    st.success(f"The volume of the sphere is equal to : **{sphere_volume}** (m³)") 
    st.success(f"Surrounded to_ **{rounded_up}** (m³)")
    
    
