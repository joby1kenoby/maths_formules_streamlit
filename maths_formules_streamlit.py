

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



 # Happy New Year 2027 # 
 
 
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Happy New Year 2027", page_icon="🎆", layout="wide")

# Hide default Streamlit padding/header for a clean full-screen look
st.markdown("""
    <style>
        #MainMenu, footer, header {visibility: hidden;}
        .block-container {padding: 0;}
        iframe {display: block;}
    </style>
""", unsafe_allow_html=True)

fireworks_html = """
<!DOCTYPE html>
<html>
<head>
<style>
  body, html {
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100vh;
    background: #070514;
    overflow: hidden;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  }
  canvas {
    display: block;
    position: absolute;
    top: 0;
    left: 0;
  }
  .message {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    text-align: center;
    color: #fff;
    font-size: clamp(2.5rem, 6vw, 5.5rem);
    font-weight: 800;
    letter-spacing: 3px;
    text-shadow: 0 0 20px rgba(255, 215, 0, 0.8), 0 0 40px rgba(255, 100, 150, 0.6);
    pointer-events: none;
    z-index: 10;
  }
</style>
</head>
<body>
  <div class="message">Happy New Year 2027</div>
  <canvas id="canvas"></canvas>

  <script>
    const canvas = document.getElementById('canvas');
    const ctx = canvas.getContext('2d');
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;

    window.addEventListener('resize', () => {
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
    });

    const particles = [];
    const rockets = [];
    const colors = ['#ffd700', '#ff4d6d', '#00f5d4', '#9b5de5', '#00bbf9', '#fee440'];

    class Rocket {
      constructor() {
        this.x = Math.random() * canvas.width;
        this.y = canvas.height;
        this.targetY = canvas.height * (0.15 + Math.random() * 0.4);
        this.speed = 6 + Math.random() * 4;
        this.color = colors[Math.floor(Math.random() * colors.length)];
      }
      update() {
        this.y -= this.speed;
        if (this.y <= this.targetY) {
          explode(this.x, this.y, this.color);
          return false;
        }
        return true;
      }
      draw() {
        ctx.beginPath();
        ctx.arc(this.x, this.y, 3, 0, Math.PI * 2);
        ctx.fillStyle = this.color;
        ctx.fill();
      }
    }

    class Particle {
      constructor(x, y, color) {
        this.x = x;
        this.y = y;
        this.color = color;
        const angle = Math.random() * Math.PI * 2;
        const speed = Math.random() * 5 + 1.5;
        this.vx = Math.cos(angle) * speed;
        this.vy = Math.sin(angle) * speed;
        this.alpha = 1;
        this.decay = Math.random() * 0.015 + 0.008;
        this.gravity = 0.05;
      }
      update() {
        this.vx *= 0.98;
        this.vy *= 0.98;
        this.vy += this.gravity;
        this.x += this.vx;
        this.y += this.vy;
        this.alpha -= this.decay;
        return this.alpha > 0;
      }
      draw() {
        ctx.save();
        ctx.globalAlpha = this.alpha;
        ctx.beginPath();
        ctx.arc(this.x, this.y, 2.5, 0, Math.PI * 2);
        ctx.fillStyle = this.color;
        ctx.fill();
        ctx.restore();
      }
    }

    function explode(x, y, color) {
      const count = 65;
      for (let i = 0; i < count; i++) {
        particles.push(new Particle(x, y, color));
      }
    }

    function animate() {
      ctx.fillStyle = 'rgba(7, 5, 20, 0.2)';
      ctx.fillRect(0, 0, canvas.width, canvas.height);

      if (Math.random() < 0.05) {
        rockets.push(new Rocket());
      }

      for (let i = rockets.length - 1; i >= 0; i--) {
        rockets[i].draw();
        if (!rockets[i].update()) rockets.splice(i, 1);
      }

      for (let i = particles.length - 1; i >= 0; i--) {
        particles[i].draw();
        if (!particles[i].update()) particles.splice(i, 1);
      }

      requestAnimationFrame(animate);
    }

    animate();
  </script>
</body>
</html>
"""

components.html(fireworks_html, height=700, scrolling=False)





import streamlit as st 
import math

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
    
    




# Formular input with Streamlit and PDF generation

import streamlit as st
from fpdf import FPDF
from datetime import date

# Page configuration
st.set_page_config(page_title="Registration Form", page_icon="📝", layout="centered")

st.title("Personal Information Form")
st.write("Fill out the details below to generate a printable PDF document.")

# 1. Create the Form
with st.form("user_info_form"):
    st.subheader("Personal Details")
    
    # Organize inputs into two columns for a cleaner layout
    col1 = st.columns(1)
    with col1:
        first_name = st.text_input("First Name *")
        last_name = st.text_input("Last Name *")
        date_of_birthday = st.date_input(
            "Date of Birth", 
            value=date(1990, 1, 1), 
            min_value=date(1900, 1, 1), 
            max_value=date.today()
        )
        age = st.text_input("age")
        address = st.text_input("Full Address", placeholder="Street, Postal Code, City, Country")
        nationality = st.text_input("Nationality")
        profession = st.text_input("profession")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number")
        
        

    # Submit button inside the form
    submitted = st.form_submit_button("Generate PDF Document", type="primary")

# 2. PDF Generation Function
def create_pdf(data):
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 12, "Personal Information Summary", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(5)
    
    # Line separator
    pdf.set_draw_color(200, 200, 200)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(8)
    
    # Populate fields
    for label, value in data.items():
        pdf.set_font("Helvetica", "B", 11)
        pdf.cell(50, 8, f"{label}:", new_x="RIGHT", new_y="TOP")
        
        pdf.set_font("Helvetica", "", 11)
        # multi_cell handles long text/addresses that wrap onto multiple lines
        safe_value = str(value) if value else "N/A"
        pdf.multi_cell(0, 8, safe_value, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)
        
    # Return the PDF as raw bytes (required by Streamlit's download button)
    return bytes(pdf.output())

# 3. Handle Form Submission
if submitted:
    # Basic validation for required fields
    if not first_name.strip() or not last_name.strip():
        st.error("Please enter at least a First Name and Last Name.")
    else:
        form_data = {
            "First Name": first_name,
            "Last Name": last_name,
            "Date of Birth": date_of_birthday.strftime("%Y-%m-%d"),
            "Age": age,
            "Address": address,
            "Nationality": nationality,
            "Profession": profession,
            "Email": email,
            "Phone": phone
        }
        
        # Generate the PDF bytes
        pdf_bytes = create_pdf(form_data)
        file_name = f"{first_name}_{last_name}_info.pdf".replace(" ", "_")
        
        st.success("Your PDF is ready! Click below to download or print it.")
        
        # Provide the download button
        st.download_button(
            label="📥 Download PDF",
            data=pdf_bytes,
            file_name=file_name,
            mime="application/pdf"
        )
