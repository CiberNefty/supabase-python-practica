## CONEXION CENTRAL
from supabase import create_client, Client

url = "https://piyuoenrmvjhmzhnmcdx.supabase.co"
key = "KEY"

supabase: Client = create_client(url, key)