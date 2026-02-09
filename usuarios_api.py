## OBTENER USUARIOS
from config import supabase

def obtener_usuarios():
    return supabase.table("usuarios").select("*").execute().data

## SIMULAR LOGIN Y TRAER "MIS TAREAS"

# Funcion para "Login falso"
def obtener_usuario_por_correo(correo):
    response = supabase.table("usuarios") \
        .select("*") \
        .eq("correo", correo) \
        .execute()
    return response.data[0] if response.data else None

