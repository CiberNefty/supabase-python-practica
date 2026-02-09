from supabase import create_client, Client

url = "https://piyuoenrmvjhmzhnmcdx.supabase.co"
key = "sb_publishable_HDnQt5BDo3EJHdh4dHWL0w_B9Z1W7St"

supabase: Client = create_client(url, key)

### LEER DATOS (GET)
# Obtener todo los datos de usuarios
usuario = supabase.table("usuarios").select("*").execute()
print(usuario)
print(usuario.data)

### Insertar datos (POST)
nueva_tarea = {
    "titulo": "Aprender Supabase",
    "descripcion": "Consultar APIs desde Python",
    "usuario_id": 1
}

insert = supabase.table("tareas").insert(nueva_tarea).execute()

print(f"\n Tarea insertada: {insert.data}")

### Realizar cambios (PUT)

update = supabase.table("tareas") \
    .update({"completada": True}) \
    .eq("id", 1) \
    .execute()

print(f"\n Tarea actualizada: {update.data}")

### Eliminar datos (DELETE)
#delete = supabase.table("tareas") \
#    .delete() \
#    .eq("id", 1) \
#    .execute()*/

#print(f"\n Tarea eliminada: {delete.data}")