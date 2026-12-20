r"""
Práctica 5.3 · Bloque 1 · ¿A dónde viaja cada dato?
---------------------------------------------------
Busca en las carpetas de la Unidad 5 los nombres de los clientes de la notaría
(los toma de los expedientes) y arma el mapa de datos en sus tres estados:
en reposo, en tránsito y en uso.

Uso:
    python mapa_datos.py

Guarda evidencias/mapa_datos.md
"""
from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent
UNIDAD = RAIZ.parent
TEXTO = {".txt", ".md", ".csv", ".jsonl", ".json", ".log"}

# Carpeta -> (qué es, quién la crea)
LUGARES = [
    (RAIZ / "expedientes", "Expedientes y documentos internos (fuente)", "la notaría"),
    (RAIZ / "salidas", "Notas que guarda el agente", "el agente"),
    (RAIZ / "evidencias", "Bitácora, métricas y reportes de esta práctica", "el agente y los scripts"),
    (UNIDAD / "practica_5_1_5_2" / "salidas", "Notas de la práctica 5.1-5.2", "el agente"),
    (UNIDAD / "practica_5_1_5_2" / "evidencias", "Registros de la práctica 5.1-5.2", "el agente y los scripts"),
]


def nombres_de_clientes() -> set[str]:
    """Nombres de personas que aparecen en los expedientes (Nombre:, herederos, albacea...)."""
    nombres: set[str] = set()
    patron = re.compile(r"[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+(?: [A-ZÁÉÍÓÚÑ][a-záéíóúñ]+){2}")
    for ruta in (RAIZ / "expedientes").glob("EXP-*"):
        texto = ruta.read_text(encoding="utf-8", errors="ignore")
        for linea in texto.splitlines():
            if re.search(r"(Nombre|hijos|nieta|Albacea)", linea, re.I):
                nombres.update(patron.findall(linea))
    return {n for n in nombres if not n.startswith(("Notaría", "Casa", "Calle"))}


def tamano(carpeta: Path) -> float:
    return sum(p.stat().st_size for p in carpeta.rglob("*") if p.is_file()) / 1024


def main() -> None:
    clientes = nombres_de_clientes()
    print(f"\n=== Mapa de datos · Escriba ===\nNombres de clientes que se buscan: {len(clientes)} "
          f"(tomados de los expedientes)\n")
    filas, hallazgos = [], []
    print("EN REPOSO (guardados en disco)")
    for carpeta, que, quien in LUGARES:
        if not carpeta.exists():
            continue
        archivos = [p for p in carpeta.rglob("*") if p.is_file() and p.suffix.lower() in TEXTO]
        con_datos = []
        for a in archivos:
            texto = a.read_text(encoding="utf-8", errors="ignore")
            veces = sum(texto.count(n) for n in clientes)
            if veces:
                con_datos.append((a, veces))
        rel = carpeta.relative_to(UNIDAD)
        marca = f"{sum(v for _, v in con_datos)} menciones en {len(con_datos)} archivo(s)" if con_datos else "sin nombres de clientes"
        print(f"  {str(rel):<34} {len(archivos):>3} archivos · {tamano(carpeta):>7.1f} KB · {marca}")
        filas.append((str(rel), que, quien, len(archivos), marca))
        if carpeta.name != "expedientes":
            for a, v in con_datos:
                hallazgos.append(f"`{a.relative_to(UNIDAD)}` guarda {v} mención(es) de clientes en texto plano, "
                                 f"fuera de la carpeta de expedientes.")
    for carpeta in (UNIDAD / "modelos", UNIDAD / "ovms" / "models"):
        if carpeta.exists():
            print(f"  {str(carpeta.relative_to(UNIDAD)):<34} pesos de modelos: no contienen datos de clientes")

    politica = yaml.safe_load((RAIZ / "politica" / "politica.yaml").read_text(encoding="utf-8"))
    aj = politica["ajustables"]
    print("\nEN TRÁNSITO (viajan entre programas)")
    transito = []
    if aj["motor"] == "genai":
        transito.append(("Agente -> modelo", "No viaja: el modelo corre dentro del mismo programa (OpenVINO GenAI)", "-"))
    else:
        transito.append(("Agente -> modelo", f"HTTP sin cifrar a {aj['ovms_url']} (no sale del equipo)", "loopback"))
    transito.append(("Navegador -> página de Escriba (5.1-5.2)", "HTTP a 127.0.0.1:8501, solo dentro del equipo", "loopback"))
    destinos = aj.get("destinos_red_permitidos") or []
    habilitadas = aj.get("herramientas_habilitadas") or []
    if "consultar_tipo_cambio" in habilitadas:
        transito.append(("Herramienta consultar_tipo_cambio -> internet",
                         "HTTPS a api.frankfurter.dev" + ("" if "api.frankfurter.dev" in destinos else " (bloqueada por la política)"),
                         "sale del equipo"))
    else:
        transito.append(("Herramientas con red", "Ninguna registrada: nada sale a internet", "-"))
    if politica["fijas"].get("telemetria") == "desactivada":
        transito.append(("Telemetría de OpenVINO", "Desactivada por la política (OPENVINO_TELEMETRY_OPTOUT=1)", "-"))
    else:
        transito.append(("Telemetría de OpenVINO -> internet", "Estadísticas de uso a www.google-analytics.com", "sale del equipo"))
    for flujo, como, alcance in transito:
        print(f"  {flujo:<42} {como}")

    print("\nEN USO (mientras se procesan)")
    uso = [("Pregunta, documentos leídos y respuesta", "RAM del proceso de Python (o del contenedor de OVMS) mientras el modelo genera"),
           ("Protección en uso", "Este equipo no ejecuta el agente en un entorno confiable (TEE). En servidores se usaría Intel TDX o SGX")]
    for q, c in uso:
        print(f"  {q:<42} {c}")

    if not politica["fijas"].get("registrar_conversacion"):
        nota = "La política actual tiene registrar_conversacion: false, así que Escriba soberano ya no guarda preguntas ni respuestas."
    else:
        nota = "La política actual permite registrar la conversación: las preguntas y respuestas se guardarán en texto."
    print("\nHALLAZGOS")
    for h in hallazgos or ["No se encontraron nombres de clientes fuera de expedientes."]:
        print(f"  - {h.replace('`', '')}")
    print(f"  - {nota}")

    md = [f"# Mapa de datos · Escriba · {datetime.now():%Y-%m-%d %H:%M}", "",
          f"Nombres de clientes buscados: {len(clientes)} (tomados de los expedientes).", "",
          "## En reposo", "", "| Carpeta | Qué guarda | Quién lo crea | Archivos | Datos de clientes |", "|---|---|---|---|---|"]
    md += [f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in filas]
    md += ["", "## En tránsito", "", "| Flujo | Cómo viaja | Alcance |", "|---|---|---|"]
    md += [f"| {a} | {b} | {c} |" for a, b, c in transito]
    md += ["", "## En uso", "", "| Dato | Dónde |", "|---|---|"] + [f"| {a} | {b} |" for a, b in uso]
    md += ["", "## Hallazgos", ""] + [f"- {h}" for h in hallazgos or ["Sin nombres de clientes fuera de expedientes."]]
    md += [f"- {nota}", "", "## Tus respuestas", "",
           "1. ¿Qué dato te sorprendió encontrar en reposo y por qué?",
           "2. ¿Tu disco está cifrado? (Configuración > Privacidad y seguridad > Cifrado del dispositivo o BitLocker)",
           "3. ¿Qué cambiarías para proteger los datos en uso si Escriba corriera en un servidor de la notaría?", ""]
    (RAIZ / "evidencias").mkdir(exist_ok=True)
    (RAIZ / "evidencias" / "mapa_datos.md").write_text("\n".join(md), encoding="utf-8")
    print("\nGuardado en evidencias\\mapa_datos.md\n")


if __name__ == "__main__":
    main()
