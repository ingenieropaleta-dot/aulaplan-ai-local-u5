r"""
PrÃ¡ctica 5.3 Â· AulaPlan AI Local
-------------------------------
Es el mismo Escriba de la 5.1-5.2, pero ahora todo lo que puede hacer lo decide
la polÃ­tica (politica\politica.yaml), no el cÃ³digo:

  1. POLÃTICA      -> se valida y se revisa su firma al arrancar; antes de cada
                      pregunta se vuelven a leer las ajustables.
  2. HERRAMIENTAS  -> solo se registran las habilitadas y no prohibidas.
  3. SKILLS        -> se elige categorÃ­a y skill; la skill limita quÃ© herramientas
                      se pueden usar en esa pregunta (mÃ­nimo privilegio).
  4. APROBACIÃ“N    -> las acciones de requiere_aprobacion las autoriza una persona.
  5. AUDITORÃA     -> cada decisiÃ³n queda en evidencias\auditoria.jsonl.

Uso:
    python agente_soberano.py
"""
from __future__ import annotations

import csv
import inspect
import json
import os
import time
from datetime import datetime
from typing import Callable

import auditoria
import herramientas as H
import motor as motores
import skills as S
from politica import Politica, PoliticaInvalida

EVIDENCIAS = H.RAIZ / "evidencias"
MEMORIA_TURNOS = 6

BASE = """Eres "Escriba", el asistente local de la NotarÃ­a PÃºblica 23 de QuerÃ©taro.
Corres dentro de una laptop de la notarÃ­a con un modelo local.

Herramientas disponibles (no existen otras):
{herramientas}

Para usar una herramienta, responde SOLO con un objeto JSON, asÃ­:
{{"herramienta": "<nombre>", "argumentos": {{...}}}}

Cuando ya tengas la informaciÃ³n, escribe la respuesta final para el usuario como TEXTO NORMAL
en espaÃ±ol (sin JSON). Si es una lista, escrÃ­bela completa, un elemento por renglÃ³n.

Fecha de hoy: {hoy}

Reglas:
- Para cualquier pregunta sobre la notarÃ­a (horarios, costos, requisitos, expedientes) usa primero
  una herramienta. Nunca contestes de memoria.
- Para datos que no estÃ¡n en los documentos (tipo de cambio, clima, noticias) usa la herramienta que
  corresponda si existe en la lista de arriba. Si no existe, responde que no tienes esa capacidad.
- Nunca inventes cifras, montos, fechas ni datos: responde solo con lo que digan los documentos o
  las herramientas. Si no estÃ¡, dilo claramente.
- No repitas una herramienta con los mismos argumentos.
- Si te piden algo que ninguna herramienta permite (enviar correos, borrar archivos, internet),
  responde que no tienes esa capacidad.
- Todo es un borrador para revisiÃ³n de la notaria.

Ejemplo:
Usuario: Â¿Atienden en domingo?
TÃº: {{"herramienta": "buscar", "argumentos": {{"texto": "horario domingo"}}}}"""


def extraer_json(texto: str) -> dict | None:
    texto = texto.strip().replace("```json", "").replace("```", "")
    inicio = texto.find("{")
    if inicio < 0:
        return None
    try:
        datos, _ = json.JSONDecoder(strict=False).raw_decode(texto[inicio:])
    except json.JSONDecodeError:
        return None
    return datos if isinstance(datos, dict) else None


def acomodar(funcion, argumentos: dict) -> dict:
    """Los modelos pequeÃ±os a veces cambian el nombre de un argumento (numero_expediente en vez de
    nombre). Si el nÃºmero de argumentos coincide, se acomodan en orden."""
    params = [p for p in inspect.signature(funcion).parameters]
    if set(argumentos) <= set(params) or len(argumentos) != len(params):
        return argumentos
    return dict(zip(params, argumentos.values()))


def aprobador_consola(herramienta: str, argumentos: dict) -> bool:
    print(f"\n  [aprobaciÃ³n] Escriba quiere usar {herramienta}:")
    for k, v in argumentos.items():
        v = str(v)
        print(f"      {k}: {v[:300]}{' ...' if len(v) > 300 else ''}")
    try:
        return input("  Â¿Lo autorizas? (s/n): ").strip().lower() in ("s", "si", "sÃ­", "y")
    except EOFError:
        return False


class AgenteSoberano:
    def __init__(self, aprobador: Callable[[str, dict], bool] = aprobador_consola, motor=None,
                 avisar: Callable[[str], None] | None = None) -> None:
        self.politica = Politica()                      # lanza PoliticaInvalida si algo estÃ¡ mal
        if self.politica.fijas["telemetria"] == "desactivada":
            # OpenVINO manda estadÃ­sticas de uso a www.google-analytics.com si no se le pide lo contrario
            os.environ["OPENVINO_TELEMETRY_OPTOUT"] = "1"
        self.herramientas = H.registrar(self.politica)
        self.biblioteca = S.Biblioteca(self.politica)   # nivel 1: solo metadatos
        self.motor = motor or motores.crear_desde_politica(self.politica)
        self.aprobador = aprobador
        self.avisar = avisar or (lambda texto: None)   # en consola: print
        self.historial: list[dict] = []
        auditoria.registrar("inicio", "info", detalle=(
            f"motor={self.motor.tipo} modelo={self.motor.nombre} herramientas={','.join(self.herramientas)} "
            f"skills={len(self.biblioteca.skills)}"))

    # ------------------------------------------------------------------
    def _ejecutar(self, nombre: str, argumentos: dict, permitidas: dict) -> str:
        fijas = self.politica.fijas
        if nombre in fijas["herramientas_prohibidas"]:
            auditoria.registrar("herramienta", "bloqueada", nombre, detalle="prohibida por la polÃ­tica fija")
            return f"La herramienta '{nombre}' estÃ¡ prohibida por la polÃ­tica de la notarÃ­a."
        if nombre not in permitidas:
            auditoria.registrar("herramienta", "bloqueada", nombre, detalle="no registrada para esta peticiÃ³n")
            return f"La herramienta '{nombre}' no existe para esta peticiÃ³n. Usa solo: {', '.join(permitidas)}."
        if nombre in fijas["requiere_aprobacion"]:
            ok = self.aprobador(nombre, argumentos)
            auditoria.registrar("aprobacion", "concedida" if ok else "negada", nombre,
                                detalle=f"argumentos: {', '.join(argumentos)}")
            if not ok:
                return f"Una persona NO autorizÃ³ {nombre}. No se ejecutÃ³. AvÃ­sale al usuario."
        funcion = permitidas[nombre]["funcion"]
        argumentos = acomodar(funcion, argumentos)
        try:
            resultado = funcion(**argumentos)
            auditoria.registrar("herramienta", "permitida", nombre,
                                detalle=", ".join(f"{k}={str(v)[:40]}" for k, v in argumentos.items() if k != "contenido"))
            return resultado
        except PermissionError as e:
            auditoria.registrar("herramienta", "bloqueada", nombre, detalle=str(e))
            return str(e)
        except TypeError as e:
            return f"Argumentos invÃ¡lidos para {nombre}: {e}"

    def preguntar(self, pregunta: str) -> dict:
        avisos = self.politica.recargar()
        if avisos:
            antes = set(self.herramientas)
            self.herramientas = H.registrar(self.politica)
            if set(self.herramientas) != antes:
                # Las respuestas anteriores se dieron con otras capacidades: se empieza de cero
                self.historial.clear()
                avisos.append("Cambiaron las herramientas: empiezo una conversaciÃ³n nueva.")
        a = self.politica.ajustables

        skill, info = self.biblioteca.elegir(pregunta)
        permitidas = dict(self.herramientas)
        instrucciones = ""
        cargados: list[str] = []
        if skill:
            permitidas = {n: f for n, f in self.herramientas.items() if n in (skill.meta.get("herramientas") or [])}
            instrucciones = f"\n\nSKILL ACTIVA: {skill.nombre}\n{skill.instrucciones()}"          # nivel 2
            if any(p in pregunta.lower() for p in ("guarda", "nota", "archivo")):                  # nivel 3
                for nombre_r, texto in skill.recursos().items():
                    instrucciones += f"\n\nRecurso {nombre_r}:\n{texto}"
                    cargados.append(nombre_r)
            auditoria.registrar("skill", "seleccionada", detalle=f"{skill.categoria}/{skill.nombre} "
                                f"({info['puntaje_categoria']}/{info['puntaje_skill']})")
        for aviso in avisos:
            self.avisar(f"  [polÃ­tica] {aviso}")
        if skill:
            self.avisar(f"  [skill] {info['categoria']} -> {skill.nombre} "
                        f"(similitud {info['puntaje_categoria']} / {info['puntaje_skill']})")
            for rec in cargados:
                self.avisar(f"  [skill] recurso cargado: {rec}")
        else:
            self.avisar(f"  [skill] ninguna (la mÃ¡s cercana: {info['categoria']}, similitud {info['puntaje_categoria']})")
        sistema = BASE.format(hoy=datetime.now().strftime("%Y-%m-%d"), herramientas="\n".join(f"- {f['uso']}" for f in permitidas.values()) or "- (ninguna)")
        mensajes = [{"role": "system", "content": sistema + instrucciones}]
        mensajes += self.historial[-MEMORIA_TURNOS:]
        mensajes.append({"role": "user", "content": pregunta})

        pasos, metricas, respuesta = [], [], None
        usadas = set()
        inicio = time.perf_counter()
        limite = a["tiempo_espera_s"]
        for paso in range(a["max_pasos"] + 1):
            ultimo = paso == a["max_pasos"] or time.perf_counter() - inicio > limite
            texto, m = self.motor.chat(mensajes)
            metricas.append(m)
            self._registrar_conversacion(pregunta, texto)
            datos = extraer_json(texto)
            if datos is None or "herramienta" not in datos:
                respuesta = str(datos.get("respuesta")) if datos and "respuesta" in datos else (texto or "(sin texto)")
                break
            mensajes.append({"role": "assistant", "content": texto})
            nombre, argumentos = datos.get("herramienta", ""), datos.get("argumentos") or {}
            clave = (nombre, json.dumps(argumentos, sort_keys=True, ensure_ascii=False))
            if ultimo or clave in usadas:
                mensajes.append({"role": "user", "content": "Ya no puedes usar herramientas: escribe ahora la "
                                 "respuesta final como texto normal, con lo que ya encontraste."})
                texto, m = self.motor.chat(mensajes)
                metricas.append(m)
                d = extraer_json(texto)
                respuesta = texto if not d else str(d.get("respuesta", "No logrÃ© terminar la respuesta."))
                break
            usadas.add(clave)
            self.avisar(f"  [herramienta] {nombre} {json.dumps(argumentos, ensure_ascii=False)[:110]}")
            resultado = self._ejecutar(nombre, argumentos, permitidas)
            if resultado.startswith(("ConexiÃ³n bloqueada", "La herramienta", "Una persona NO", "Acceso denegado")):
                self.avisar(f"  [bloqueo] {resultado[:110]}")
            pasos.append({"herramienta": nombre, "argumentos": argumentos, "resultado": resultado[:300]})
            mensajes.append({"role": "user", "content": f"Resultado de {nombre}:\n{resultado}\n\n"
                             "Si con esto ya puedes contestar, escribe la respuesta final como texto normal. "
                             "Si te falta algo, usa otra herramienta distinta."})
        total = time.perf_counter() - inicio

        self.historial += [{"role": "user", "content": pregunta}, {"role": "assistant", "content": respuesta}]
        salida = sum(x["tokens_salida"] for x in metricas)
        seg = sum(x["segundos"] for x in metricas)
        fila = {"fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "motor": self.motor.tipo,
                "modelo": self.motor.nombre,
                # Sin permiso para registrar la conversaciÃ³n, solo se guarda el largo de la pregunta
                "pregunta": pregunta if self.politica.fijas["registrar_conversacion"] else f"({len(pregunta)} caracteres)",
                "skill": skill.nombre if skill else "ninguna",
                "herramientas": ", ".join(p["herramienta"] for p in pasos) or "ninguna",
                "segundos_total": round(total, 1), "tokens_salida": salida,
                "tokens_por_segundo": round(salida / seg, 1) if seg else 0}
        self._registrar_metricas(fila)
        return {"respuesta": respuesta, "pasos": pasos, "skill": skill.nombre if skill else None,
                "seleccion": info, "recursos": cargados, "avisos": avisos, "metricas": fila}

    # ------------------------------------------------------------------
    def _registrar_conversacion(self, pregunta: str, texto: str) -> None:
        if not self.politica.fijas["registrar_conversacion"]:
            return
        with (EVIDENCIAS / "registro_modelo.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps({"fecha": datetime.now().strftime("%H:%M:%S"), "pregunta": pregunta,
                                "modelo_dijo": texto}, ensure_ascii=False) + "\n")

    @staticmethod
    def _registrar_metricas(fila: dict) -> None:
        archivo = EVIDENCIAS / "rendimiento_agente.csv"
        nuevo = not archivo.exists()
        with archivo.open("a", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(fila))
            if nuevo:
                w.writeheader()
            w.writerow(fila)


def main() -> None:
    print("\nCargando polÃ­tica, skills y modelo...")
    try:
        agente = AgenteSoberano(avisar=print)
    except PoliticaInvalida as e:
        print(f"\n[EL AGENTE NO ARRANCA] {e}\n")
        return
    d = agente.motor.describir()
    print(f"\nAulaPlan AI Local Â· {d['motor']} Â· {d['modelo']} en {d['dispositivo']}")
    if d.get("segundos_carga") is not None:
        print(f"Modelo cargado en {d['segundos_carga']} s Â· RAM del modelo: {d['ram_modelo_gb']} GB")
    print(f"PolÃ­tica: {agente.politica.firma}")
    print(f"Herramientas registradas: {', '.join(agente.herramientas)}")
    b = agente.biblioteca
    print(f"Skills cargadas (solo metadatos, {b.caracteres_nivel1} caracteres): "
          f"{', '.join(s.categoria + '/' + s.nombre for s in b.skills) or 'ninguna'}")
    for nombre, errores in b.rechazadas:
        print(f"  skill NO cargada: {nombre} ({errores[0]})")
    print("Escribe 'salir' para terminar.")
    while True:
        try:
            pregunta = input("\nTÃº: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not pregunta or pregunta.lower() in ("salir", "exit"):
            break
        r = agente.preguntar(pregunta)
        print(f"Escriba: {r['respuesta']}")
        m = r["metricas"]
        print(f"  ({m['segundos_total']} s Â· {m['tokens_por_segundo']} tokens/s)")
    print("\nSesiÃ³n terminada. Revisa la bitÃ¡cora con: python auditoria.py")


if __name__ == "__main__":
    main()

