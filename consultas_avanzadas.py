from config import supabase

# WHERE edad mayor a cierta edad
def usuarios_mayores_a(edad):
    return supabase.table("usuarios") \
        .select("*") \
        .gt("edad", edad) \
        .execute().data

# LIKE (busca por texto)
def tareas_con_palabra(palabra):
    return supabase.table("tareas") \
        .select("*") \
        .ilike("titulo", f"%{palabra}%") \
        .execute().data

# ORBDER BY edad descendente
def usuarios_ordenados_por_edad():
    return supabase.table("usuarios") \
        .select("*") \
        .order("edad", desc=True) \
        .execute().data

# JOIN + Tareas
def tareas_y_usuario():
    return supabase.table("tareas") \
        .select("titulo, completada, usuarios(nombre,id)") \
        .execute().data