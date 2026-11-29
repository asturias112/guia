"""Fichas de fases de los PTS 01-03 (transcritas de los esquemas de bloques azules)."""
import json, sys
dest = sys.argv[1]

def P(quien, n, titulo, *puntos):
    return {"quien": quien, "n": n, "titulo": titulo, "puntos": list(puntos)}

RECEP = P("Jefe de turno", 1, "Recepción aviso",
          "Toma de datos (localización, accesos, víctimas, magnitud, riesgos).",
          "Confirmar activación de otros recursos.",
          "Confirmar con 112 medios a movilizar.")
TRAY = P("Dotación", 2, "Trayecto de ida",
         "JT mantendrá contacto con el 112, recabando nueva información que pudiera surgir durante el trayecto de ida a la emergencia.")
PARAB = ("A la llegada a la emergencia, el jefe de turno confirmará la misma a la sala del 112, indicando asimismo "
         "un breve informe de situación (**informe parabrisas**) «estoy/veo», comunicando la situación del siniestro "
         "y solicitando más medios en caso necesario.")

fichas = {
 "incendios-estructurales": {
  "titulo": "Incendios estructurales", "pts": "PTS 02",
  "fuente": "PTS 02 Incendios estructurales, esquema de fases (págs. 16-17 del PDF)",
  "fases": [
   {"n": 1, "titulo": "Recepción y movilización", "pasos": [RECEP, TRAY]},
   {"n": 2, "titulo": "Llegada a la emergencia", "pasos": [
     P("Jefe de turno", 3, "Informe parabrisas", PARAB),
     P("Dotación", 4, "Posicionamiento vehículos",
       "Garantizar protección y operatividad.",
       "Reservar espacio para **AEA** (prioritario).",
       "Prever incorporación nuevos vehículos.")]},
   {"n": 3, "titulo": "Valoración exterior 360", "pasos": [
     P("Mando operativo", 5, "Valoración 360º",
       "Valoración exterior, recabar información (FFCCS, vecinos, familiares).",
       "Víctimas, accesos, riesgos inminentes.",
       "Zonificar.",
       "**PLAN DE SEGURIDAD**"),
     P("Dotación", 6, "Plan de seguridad",
       "Colocación de EPI adecuado.",
       "Ayuda a JT en tareas de seguridad inicial (zonificación, riesgos inminentes, cortes de suministros exteriores).",
       "Preparar material para primeras acciones (acciones inmediatas).")]},
   {"n": 4, "titulo": "Rescates y riesgos inminentes", "pasos": [
     P("Jefe de turno", 5, "Valoración interior",
       "Acceso (acompañado) para valoración situación interior.",
       "Confinar zonas de incendio (sectores).",
       "Valoración estructural.",
       "Decidir **PLAN DE OPERACIONES**."),
     P("Dotación", 6, "Acciones inmediatas",
       "Según lo establecido por el JT.",
       "Si procede, rescate por fachada con AEA.",
       "Si procede, evacuación o confinamiento.",
       "Control de riesgos inminentes.",
       "Si procede, ablandado.",
       "Preparación tendidos.",
       "Preparación ventilador.")]},
   {"n": 5, "titulo": "Control propagación y extinción", "pasos": [
     P("Jefe de turno / Mando", 7, "Seguimiento y reevaluación",
       "Evaluación continua de la situación, estado personal, control aire, etc.",
       "Corregir Plan de Operaciones en caso necesario.",
       "Relevos, logística, etc."),
     P("Dotación", 8, "Control / extinción",
       "Según lo establecido por el JT.",
       "Control de humos y gases.",
       "Evitar propagación interior / exterior.",
       "En el exterior, preparación de material, abastecimientos, zona de ERA para relevos, etc.")]},
   {"n": 6, "titulo": "Restitución de la normalidad", "pasos": [
     P("Jefe de turno / Mando", 9, "Evaluación final",
       "Evaluación estructural.",
       "Evaluación riesgo de reignición y gases de la combustión.",
       "Toma de datos para parte."),
     P("Dotación", 10, "Desescombro",
       "Ventilación post incendio.",
       "Estabilización estructural.",
       "Desescombro para eliminación de puntos calientes.",
       "Medición de gases.",
       "Señalización y/o precinto.",
       "Revisión post incendio (2 h).")]},
  ]},
 "incendios-forestales": {
  "titulo": "Incendios forestales", "pts": "PTS 01",
  "fuente": "PTS 01 Incendios forestales v2, esquema de fases (págs. 22-23 del PDF)",
  "fases": [
   {"n": 1, "titulo": "Recepción y movilización", "pasos": [RECEP, TRAY]},
   {"n": 2, "titulo": "Llegada a la emergencia", "pasos": [
     P("Responsable intervención", 3, "Informe parabrisas", PARAB,
       "Obtener y compartir **coordenadas**."),
     P("Dotación", 4, "Posicionamiento vehículos",
       "Lugar no afectado previsible por incendio. Seguridad y operatividad.",
       "Siempre en **posición de salida**.")]},
   {"n": 3, "titulo": "Valoración exterior 360", "pasos": [
     P("Responsable intervención", 5, "Valoración inicial",
       "Valores amenazados.",
       "Seguridad intervinientes y población.",
       "Comportamiento del fuego.",
       "Evolución previsible.",
       "Topografía, accesos, vías de escape.",
       "Condiciones meteorológicas.",
       "**IGP**",
       "**PLAN DE SEGURIDAD (OACEL)**"),
     P("Dotación", 6, "Plan de seguridad (OACEL)",
       "Colocación de EPI adecuado.",
       "Confirmar comunicaciones.",
       "Ayuda a JT en tareas de valoración inicial.",
       "Preparar material para primeras acciones (acciones inmediatas).")]},
   {"n": 4, "titulo": "Acciones inmediatas. Riesgos inminentes", "pasos": [
     P("Responsable intervención", 5, "Plan de operaciones",
       "Valorar estrategia y táctica más adecuada.",
       "Determinar tipo de ataque inicial.",
       "Determinar suficiencia de medios.",
       "Transmitir **Plan** a intervinientes."),
     P("Dotación", 6, "Plan de operaciones",
       "Según lo establecido por Responsable.",
       "Velar por la seguridad personal y de los demás intervinientes.",
       "Conocer y comprender el Plan de Operaciones. Consultar en caso de duda.",
       "Atención continua a la evolución del incendio, comunicando cualquier situación que requiera tomar nuevas medidas (**OACEL**).")]},
   {"n": 5, "titulo": "Control propagación y extinción", "pasos": [
     P("Responsable intervención", 7, "Seguimiento y reevaluación",
       "Evaluación continua de la situación, estado personal, etc. Recalcular **IGP**.",
       "Corregir Plan de Operaciones en caso necesario. Escalar a Primer Ataque / Ataque ampliado en caso necesario.",
       "Relevos, logística, etc."),
     P("Dotación", 8, "Control / extinción",
       "Según lo establecido en el Plan.",
       "Velar por la seguridad personal y de los demás intervinientes.",
       "Conocer y comprender el Plan de Operaciones. Consultar en caso de duda.",
       "Atención continua a la evolución del incendio, comunicando cualquier situación que requiera tomar nuevas medidas (**OACEL**).")]},
   {"n": 6, "titulo": "Restitución de la normalidad", "pasos": [
     P("Responsable intervención", 9, "Liquidación y vigilancia",
       "Evaluación riesgo de reproducción.",
       "Planificar tareas de remate/liquidación.",
       "Determinar necesidad de vigilancia/revisión posterior.",
       "Toma de datos para parte."),
     P("Dotación", 10, "Liquidación y vigilancia",
       "Según lo establecido por Responsable.")]},
  ]},
 "accidentes-trafico": {
  "titulo": "Accidentes de tráfico", "pts": "PTS 03",
  "fuente": "PTS 03 Rescate en accidentes de tráfico, esquema de fases (págs. 13-14 del PDF)",
  "fases": [
   {"n": 1, "titulo": "Recepción y movilización", "pasos": [RECEP, TRAY]},
   {"n": 2, "titulo": "Llegada a la emergencia", "pasos": [
     P("Jefe de turno", 3, "Informe parabrisas", PARAB),
     P("Dotación", 4, "Posicionamiento vehículos",
       "Garantizar protección de la escena.",
       "Proteger con **BUP** zona más expuesta.",
       "Prever incorporación nuevos vehículos.")]},
   {"n": 3, "titulo": "Valoración entorno + víctima", "pasos": [
     P("Mando operativo", 5, "Valoración 360º",
       "Valoración exterior, perimetral, verificar riesgos inminentes.",
       "Valorar si el entorno es seguro / inseguro.",
       "Valoración estado de víctimas.",
       "**PLAN DE SEGURIDAD**"),
     P("Dotación", 6, "Plan de seguridad",
       "Colocación de EPI adecuado.",
       "Señalización (en ausencia de GC).",
       "Tareas de seguridad inicial (iluminación, riesgos inminentes).",
       "Preparar material para primeras acciones (acciones inmediatas).")]},
   {"n": 4, "titulo": "Estabilización", "pasos": [
     P("Jefe de turno / Mando · fases 4, 5 y 6", 7, "Plan de operaciones / dirección y supervisión de acciones",
       "Con la información de la valoración y las circunstancias presentes, decidir **PLAN DE EXCARCELACIÓN** → comunicarlo.",
       "Supervisar, dirigir y coordinar todas las acciones a ejecutar por los intervinientes.",
       "En caso de un cambio de las circunstancias, reevaluar y corregir las acciones."),
     P("Dotación", 8, "Estabilización / seguridad",
       "Asegurar vehículos en posición inestable.",
       "Impedir movimientos del vehículo.",
       "Retirar llaves del contacto.",
       "Desembornado de baterías.",
       "Protección de airbags.",
       "Prevención de incendios.")]},
   {"n": 5, "titulo": "Abordaje / excarcelación", "pasos": [
     P("Dotación", 9, "Abordaje / excarcelación",
       "Crear un hueco de acceso seguro para los sanitarios.",
       "En ausencia de SAMU, prestar primeros auxilios según **XABCDE**.",
       "Ejecutar las tareas del Plan de Excarcelación establecido por JT.")]},
   {"n": 6, "titulo": "Extracción", "pasos": [
     P("Dotación", 10, "Extracción",
       "Según lo establecido por el JT en el Plan de Excarcelación.",
       "En colaboración con SAMU, manteniendo siempre el **eje espinal alineado** (cabeza-cuello-tronco).")]},
   {"n": 7, "titulo": "Restitución de la normalidad", "pasos": [
     P("JT · Dotación", None, "Labores finales",
       "Toma de datos.",
       "Despeje de la calzada.")]},
  ]},
}

for id_, f in fichas.items():
    d = {
        "titulo": f["titulo"],
        "estado": "vigente",
        "descripcion": f"Fases de la intervención según el {f['pts']}.",
        "bloques": [{"tipo": "fases", "fases": f["fases"]}],
        "fuente": f["fuente"],
        "actualizado": "29/11/2026",
    }
    json.dump(d, open(f"{dest}/{id_}.json", "w"), ensure_ascii=False, indent=2)
    open(f"{dest}/{id_}.json", "a").write("\n")
print("ok")
