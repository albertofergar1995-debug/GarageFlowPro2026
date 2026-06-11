import requests
from requests.auth import HTTPDigestAuth
from supabase import create_client, Client
import time

# --- CONFIGURACIÓN ---
URL_SB = "https://zossesahdnxkreicvoee.supabase.co"
KEY_SB = "sb_publishable_R2zz42mhau3LoawEekN98g_4bS3BZpQ"
supabase: Client = create_client(URL_SB, KEY_SB)

IP_CAM = "192.168.1.108"
USER_CAM = "admin"
PASS_CAM = "Gar2026@@@1"
URL_EVENTOS = f"http://{IP_CAM}/cgi-bin/eventManager.cgi?action=attach&codes=[All]"

# Memoria para no saturar con la misma matrícula
memoria_detecciones = {}

def registrar_en_supabase(plate, brand="Dahua"):
    ahora = time.time()
    if plate in memoria_detecciones and (ahora - memoria_detecciones[plate]) < 30:
        return

    try:
        memoria_detecciones[plate] = ahora
        print(f"🚗 Detectado: {plate}")

        # --- SOLUCIÓN AL ERROR 23505 ---
        # Usamos .upsert() en lugar de .insert() para la tabla vehiculo.
        # on_conflict='matricula' le dice que si la matrícula ya existe, no dé error.
        supabase.table("vehiculo").upsert(
            {"matricula": plate, "marca": brand, "id_cliente": 1},
            on_conflict="matricula"
        ).execute()

        # Insertamos la entrada en el flujo del taller (Esto siempre crea una fila nueva con fecha actual)
        registro = {
            "id_matricula": plate,
            "descripcion": "CAPTURA AUTOMÁTICA ANPR",
            "id_tipo_averia": 9, 
            "id_mecanico": 9, 
            "id_estado_vehiculo": 1
        }
        supabase.table("tablaGarageFlow").insert(registro).execute()
        
        print(f"✅ Registro completado para {plate}")

    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    print("📡 Escuchando cámara (Modo Upsert)...")
    r = requests.get(URL_EVENTOS, auth=HTTPDigestAuth(USER_CAM, PASS_CAM), stream=True, timeout=None)
    for line in r.iter_lines():
        if line:
            chunk = line.decode('utf-8', errors='ignore')
            if '"PlateNumber" :' in chunk:
                plate = chunk.split(':')[-1].strip().replace('"', '').replace(',', '')
                if plate and plate != "Unknown":
                    registrar_en_supabase(plate.upper())

if __name__ == "__main__":
    main()