from config import supabase

# Insertar varias tareas
def insertar_tareas(lista_tareas):
    response = supabase.table("tareas").insert(lista_tareas).execute()
    return response.data

# Consultar tareas por usuario
def tareas_por_usuario(usuario_id):
    response = supabase.table("tareas") \
        .select("*") \
        .eq("usuario_id", usuario_id) \
        .execute()
    return response.data

# Filtrar tareas completadas
def tareas_completadas():
    response = supabase.table("tareas") \
        .select("*") \
        .eq("completada", True) \
        .execute()
    return response.data
    
# Actuilizar una tarea
def actualizar_tarea(titulo_tarea, cambio):
    response = supabase.table("tareas") \
        .update(cambio) \
        .eq("titulo", titulo_tarea) \
        .execute()
    return response.data

## Marcar una tarea como completada
def marcar_completada(titulo_tarea):
    response = supabase.table("tareas") \
        .update({"completada": True}) \
        .eq("titulo", titulo_tarea) \
        .execute()
    return response.data

## Ver tareas pendientes
def tareas_pendientes():
    response = supabase.table("tareas") \
        .select("*") \
        .eq("completada", False) \
        .execute()
    return response.data

## Tareas ordenadas por fecha ( mas nuevas primero)
def tareas_ordenadas():
    response = supabase.table("tareas") \
        .select("*") \
        .order("creada_en", desc=True) \
        .execute()
    return response.data

## Funcion para traer tareas con datos del usuario (join)
def tareas_con_usuario():
    response = supabase.table("tareas") \
        .select("id, titulo, completada, usuarios(nombre, correo)") \
        .execute()
    return response.data

## Tareas con nombre del usuario (for)
def monstrar_tareas_con_usuario():
    tareas = tareas_con_usuario()
    for t in tareas:
        print(f"\nTarea: {t['titulo']}")
        print(f"Completada: {t['completada']}")
        print(f"Usuario: {t['usuarios']['nombre']} - {t['usuarios']['correo']}")
        print("-" * 40)
# _------------------------------------------------------------

# Funcion para traer tareas de un usuario logueado
def mis_tareas(usuario_id):
    response = supabase.table("tareas") \
        .select("*") \
        .eq("usuario_id", usuario_id) \
        .execute()
    return response.data