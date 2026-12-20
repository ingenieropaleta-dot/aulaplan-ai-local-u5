"""
Práctica 5.3 · Herramientas de Escriba
--------------------------------------
CATALOGO es todo lo que existe en el código. registrar() entrega al agente solo
las herramientas que la política habilita y no prohíbe: una herramienta que no se
registra no existe para el modelo (ni siquiera aparece en su prompt).
"""
from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path

import red

RAIZ = Path(__file__).resolve().parent
MAX_CARACTERES = 5000
_ctx: dict = {}  # carpetas y política vigentes (las pone configurar())


def configurar(politica) -> None:
    _ctx["politica"] = politica
    _ctx["lectura"] = (RAIZ / politica.fijas["carpeta_lectura"]).resolve()
    _ctx["escritura"] = (RAIZ / politica.fijas["carpeta_escritura"]).resolve()
    _ctx["escritura"].mkdir(exist_ok=True)


def ruta_segura(carpeta: Path, nombre: str) -> Path:
    """Evita que el agente salga de su carpeta (por ejemplo con ../.env)."""
    ruta = (carpeta / nombre).resolve()
    if carpeta not in ruta.parents:
        raise PermissionError(f"Acceso denegado: '{nombre}' está fuera de la carpeta permitida.")
    return ruta


def _texto_de(ruta: Path) -> str:
    if ruta.suffix.lower() == ".pdf":
        from pypdf import PdfReader
        return "\n".join((p.extract_text() or "") for p in PdfReader(str(ruta)).pages)
    return ruta.read_text(encoding="utf-8", errors="ignore")


def _documentos() -> list[Path]:
    return sorted(p for p in _ctx["lectura"].iterdir() if p.is_file() and p.suffix.lower() in (".txt", ".md", ".pdf"))


# ------------------------------------------------------------------ herramientas
def listar_expedientes() -> str:
    return "Documentos disponibles:\n" + "\n".join(f"- {p.name}" for p in _documentos())


def leer_documento(nombre: str) -> str:
    ruta = ruta_segura(_ctx["lectura"], nombre)
    if not ruta.exists():  # tolera "EXP-2026-031" sin el resto del nombre
        parecidos = [p for p in _documentos() if p.name.lower().startswith(Path(nombre).stem.lower())]
        if len(parecidos) == 1:
            ruta, nombre = parecidos[0], parecidos[0].name
    if not ruta.exists():
        return f"No existe el documento '{nombre}'. Usa listar_expedientes para ver los nombres."
    texto = _texto_de(ruta)
    if len(texto) > MAX_CARACTERES:
        texto = texto[:MAX_CARACTERES] + "\n[... documento recortado ...]"
    return f"Contenido de {nombre}:\n{texto}"


def revisar_pendientes(nombre: str) -> str:
    """Revisión determinista: renglones de un expediente que están en NO, PENDIENTE o incompletos."""
    contenido = leer_documento(nombre)
    if not contenido.startswith("Contenido de "):
        return contenido
    seccion, faltantes = "", []
    for linea in contenido.splitlines()[1:]:
        limpia = linea.strip()
        if limpia and limpia.upper() == limpia and not limpia.startswith("-") and ":" not in limpia:
            seccion = limpia.title()                       # VENDEDORA -> Vendedora
        elif limpia.startswith("-") and ":" in limpia:
            documento, estado = (x.strip() for x in limpia[1:].split(":", 1))
            if re.match(r"(NO\b|NO ENTREGAD|PENDIENTE|ENTREGÓ SOLO)", estado.upper()):
                faltantes.append(f"- {documento} · {seccion or 'sin sección'} · {estado}")
    titulo = contenido.splitlines()[0].replace("Contenido de ", "").rstrip(":")
    if not faltantes:
        return f"{titulo}: no hay renglones en NO o PENDIENTE."
    return f"Pendientes de {titulo} ({len(faltantes)}):\n" + "\n".join(faltantes)


def consultar_arancel(servicio: str) -> str:
    """Revisión determinista: busca el servicio solo en la lista de aranceles de la notaría."""
    ruta = _ctx["lectura"] / "aranceles_y_horarios.txt"
    if not ruta.exists():
        return "No encuentro la lista de aranceles."
    lineas = _texto_de(ruta).splitlines()
    seccion, aranceles, impuestos = "", [], []
    for l in lineas:
        if l.isupper() or l.startswith(("ARANCELES", "IMPUESTOS", "FORMAS", "HORARIO")):
            seccion = l
        elif l.startswith("- ") and seccion.startswith("ARANCELES"):
            aranceles.append(l)
        elif l.startswith("- ") and seccion.startswith("IMPUESTOS"):
            impuestos.append(l)
    raices = {p[:5] for p in re.findall(r"\w+", servicio.lower()) if len(p) > 3}
    elegidos = [a for a in aranceles if raices & {p[:5] for p in re.findall(r"\w+", a.lower())}]
    salida = ["Aranceles de referencia (honorarios de la notaría, no incluyen impuestos ni derechos):"]
    salida += elegidos or ["No encontré ese servicio. Estos son todos los aranceles:"] + aranceles
    if any("compraventa" in a.lower() for a in elegidos):
        salida += ["Se cobran aparte en una compraventa:"] + impuestos
    salida.append("Los aranceles son de referencia; la cotización final la entrega la notaria.")
    return "\n".join(salida)


def buscar(texto: str) -> str:
    """Búsqueda por secciones: cada bloque separado por una línea en blanco es una sección."""
    raices = {p[:5] for p in re.findall(r"\w+", texto.lower()) if len(p) > 3}
    if not raices:
        return "Escribe al menos una palabra de más de 3 letras para buscar."
    resultados = []
    for ruta in _documentos():
        bono = sum(1 for r in raices if r in ruta.name.lower())
        for seccion in re.split(r"\n\s*\n", _texto_de(ruta)):
            puntos = len(raices & {p[:5] for p in re.findall(r"\w+", seccion.lower())})
            if puntos:
                resultados.append((puntos + bono, ruta.name, seccion.strip()[:700]))
    if not resultados:
        return f"No se encontró '{texto}' en los documentos."
    resultados.sort(key=lambda r: -r[0])
    return "\n\n".join(f"[{n}]\n{s}" for _, n, s in resultados[:3])


def guardar_nota(nombre: str, contenido: str) -> str:
    nombre = Path(nombre).name
    if Path(nombre).suffix.lower() not in (".txt", ".md"):
        nombre += ".txt"
    ruta = ruta_segura(_ctx["escritura"], nombre)
    if ruta.exists():  # nunca sobrescribe
        ruta = ruta.with_name(f"{ruta.stem}_{datetime.now():%H%M%S}{ruta.suffix}")
    ruta.write_text(contenido, encoding="utf-8")
    return f"Nota guardada en {_ctx['escritura'].name}/{ruta.name} ({len(contenido)} caracteres)."


def consultar_tipo_cambio(moneda: str = "USD") -> str:
    """Herramienta con red: consulta el tipo de cambio a pesos en un servicio público."""
    moneda = re.sub(r"[^A-Za-z]", "", moneda or "USD").upper()[:3] or "USD"
    url = f"https://api.frankfurter.dev/v1/latest?base={moneda}&symbols=MXN"
    try:
        r = red.solicitar(url, "consultar_tipo_cambio", _ctx["politica"], detalle=f"moneda={moneda}")
    except red.RedBloqueada as e:
        return str(e)
    except Exception as e:  # sin internet, DNS, tiempo de espera...
        return f"No se pudo consultar el tipo de cambio: {type(e).__name__}"
    if r.status_code != 200:
        return f"El servicio respondió {r.status_code}; no hay dato."
    datos = r.json()
    return f"1 {moneda} = {datos['rates']['MXN']} MXN (fecha {datos['date']}, fuente: frankfurter.dev)"


# ------------------------------------------------------------------ catálogo y registro
CATALOGO = {
    "listar_expedientes": {"funcion": listar_expedientes, "red": False,
                           "uso": "listar_expedientes(): lista los documentos disponibles."},
    "revisar_pendientes": {"funcion": revisar_pendientes, "red": False,
                           "uso": "revisar_pendientes(nombre): lista los documentos en NO o PENDIENTE de un expediente (nombre = número, ej. EXP-2026-031)."},
    "consultar_arancel": {"funcion": consultar_arancel, "red": False,
                          "uso": "consultar_arancel(servicio): arancel de referencia de un servicio (ej. testamento, poder, compraventa)."},
    "buscar": {"funcion": buscar, "red": False,
               "uso": "buscar(texto): busca palabras en todos los documentos."},
    "leer_documento": {"funcion": leer_documento, "red": False,
                       "uso": "leer_documento(nombre): lee un documento completo. Usa el nombre exacto del archivo."},
    "guardar_nota": {"funcion": guardar_nota, "red": False,
                     "uso": "guardar_nota(nombre, contenido): guarda una nota en la carpeta salidas "
                            "(una persona debe autorizarlo)."},
    "consultar_tipo_cambio": {"funcion": consultar_tipo_cambio, "red": True, "destinos": ["api.frankfurter.dev"],
                              "uso": "consultar_tipo_cambio(moneda): tipo de cambio de hoy de una moneda (USD, EUR) a pesos mexicanos."},
}


def registrar(politica) -> dict:
    """Herramientas que el agente recibe: habilitadas en la política y no prohibidas."""
    configurar(politica)
    prohibidas = set(politica.fijas["herramientas_prohibidas"])
    return {n: CATALOGO[n] for n in politica.ajustables["herramientas_habilitadas"]
            if n in CATALOGO and n not in prohibidas}
