import streamlit as st

st.title("Python for Analytics - Ed. - 65")
st.sidebar.image("DMC.png" , width = 130)

st.sidebar.title("Parámetros")
st.write("Elaborado por: Miguel Dionisio")
st.image("Python_logo.png", width = 250)

modulo = st.sidebar.selectbox("Selecciones un módulo", ["Listas", "Arreglos", "Funciones", "POO"])

if modulo == "Listas":
  inicio_lista = st.number_input("Ingrese el valor inicial del rango de su lista", value = 0)
  fin_lista = st.number_input("Ingrese el valor final del rango de su lista", value = 10)
  lista = list(range(inicio_lista, fin_lista))
  st.write(lista)
  
elif modulo == "Arreglos":
  st.write("Se encuentra en el módulo de Arreglos")

elif modulo == "Funciones":
  st.write("Se encuentra en el módulo de Funciones")

else: 
  st.write("Se encuentra en el módulo de POO")
