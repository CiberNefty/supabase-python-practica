## AQUI EJECUTAMOS TODO
from tareas_api import actualizar_tarea, insertar_tareas, tareas_con_usuario, tareas_ordenadas, tareas_por_usuario, tareas_completadas, marcar_completada, tareas_pendientes, monstrar_tareas_con_usuario, mis_tareas
from usuarios_api import obtener_usuario_por_correo
from consultas_avanzadas import *
"""
# Insertar varias veces de una sola vez
tareas_nuevas = [
    {"titulo": "Aprender SQL", "descripcion": "Practicar Joins", "usuario_id": 1},
    {"titulo": "Aprender APIs", "descripcion": "Entender Get y Post", "usuario_id": 1},
    {"titulo": "Hacer proyecto", "descripcion": "Sistema con Supabase", "usuario_id": 2},
    {"titulo": "Entender como se comunica excel y pthon", "descripcion": "Practica con Excel y APis", "usuario_id": 3},
]


insertadas = insertar_tareas(tareas_nuevas)
print(f"Tareas insertadas: {insertadas}")

  # Consultar tareas del usuario 1
print(f"\nTareas del usuario 1:\n {tareas_por_usuario(1)}")

# Vert Tareas completadas:
print(f"\nTareas completadas:\n {tareas_completadas()}")

# Actualizar una tarea
cambioNUevo = {"descripcion": "Practicar Get, Post, Put y Delete para entender mejor las APIs"}
print(f"\nTarea actualizada:\n {actualizar_tarea('Aprender APIs', cambioNUevo)}")
"""
## ------------------------------------------------------------
# Marcar una tarea como completada
"""print("\nMarcando tarea como completada...")
print(marcar_completada("Aprender SQL"))

# Ver tareas pendientes
print(f"\nTareas pendientes:\n {tareas_pendientes()}")

# Tareas odenada por fecha
print(f"\nTareas ordenadas por fecha:\n {tareas_ordenadas()}")"""
## ------------------------------------------------------------

# Tareeas con datos del usuario (join)
"""
print("\nTAREAS CON INFORMACION DEL USUARIO:")
print(tareas_con_usuario())

print(f"\nNUEVA TAREA PARA Carlos: {insertar_tareas([{"titulo": "Aprender SQL", "descripcion": "Practicar Joins","completada": False, "usuario_id": 3}])}")

# Tareas con nombre del usuario (for)
monstrar_tareas_con_usuario() 

print("\nSIMULANDO LOGIN...")

usuario = obtener_usuario_por_correo("danield@email.com")

if usuario: 
    print(f"\nBienvenido {usuario['nombre']} !!")
    print("Estas son tus tareas:")
    print(mis_tareas(usuario["id"]))
else:
    print("Usuario no encontrado.")
"""
# ------------------------------------------------------------
# PRobamos con bucles nuestras consultas_avanzadas.py

print(f"\nUSUARIOS MAYORES A 24:")
for u in usuarios_mayores_a(24):
    print(u)

print("\nTAREAS QUE CONTIENEN 'API")
for t in tareas_con_palabra("API"):
    print(t)

print("\nUSUARIOS ORDENADOS POR EDAD DESCENDENTE:")
for u in usuarios_ordenados_por_edad():
    print(f"{u['nombre']} - {u['edad']} años")

print("\nTAREAS CON NOMBRE DE USUARIO (JOIN):")
for t in tareas_y_usuario():
    print(f"{ t['titulo']}  → Le pertenece a: { t['usuarios']['nombre'] } ID:{ t['usuarios']['id'] }")


