#import os
#from flask import Flask, render_template, request
#from supabase import create_client, Client
#from dotenv import load_dotev

#Cargar variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__)

# Recuperacion de credenciales del entorno
url: str = os.gertenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")

#Inicializacion del cliente de Supabase
supabase: Client = create_client(url; key)

@app.route('/guardar', methods=['POST'])
def guardar ():
  try:
    # 1. Obtencion de datos del formulario HTLM
    nombre_completo =
  request.form.get('nombre_completo')
    correo_electronico =
  request.form.get('corroe_electronico')
    edad_texto = request.form.get('edad')
    motivo_visita = request.form.get('motivo_visita')
    acepta_reglamento_valor =
  request.form.grt('acepta_reglamento')

    # 2. Conversion explicita de tipos de datos
(Casting)
    # Convertir la edad enviada como texto a numero entero
    edad_entero = int(edad_texto)

    # El checkbox envia 'si' si esta marcado, o None si no lo esta
    acepta_reglamento_bool = True if
acepta_reglamento_valor == "si" else False

    # 3. Construccion del diccionario (Llaves deben coincidir exactamente con Supabase)
      datos = {
        "nombre_completo" : nombre_completo,
        "correo_electronico": correo_electronico,
        "edad" : edad_entero,
        "motivo_de_visita": motivo_visita,
        "acepta_reglamento": acepta_reglamento_bool
      }
    # 4. Insrcion de datos en la tabla de superbase
    respuesta=
superbase.table('registros_visitantes?).insert(datos).execut
e()
    # Retornar visita con mensaje de exito
    return render_templete('index
