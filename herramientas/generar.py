"""Arma index.html con los temas de cada curso.

Uso, desde la carpeta del sitio:
    python herramientas/generar.py ../

El argumento es la carpeta donde están clonados los repos de la comunidad. Lee la tabla de temas de cada README
(las filas que enlazan a NN_tema/teoria.md), así el sitio no se desactualiza cuando se suma un tema.
"""
import html
import pathlib
import re
import sys

ORG = "https://github.com/informatica-administrativa-unah"
SITIO = "https://informatica-administrativa-unah.github.io/"
RAIZ = pathlib.Path(__file__).resolve().parent.parent

CURSOS = [
    ("sql-de-cero-a-avanzado", "SQL de cero a avanzado", "sql",
     "Consultas reales sobre la base de una empresa hondureña de práctica, con ventas, inventario y planilla en lempiras. "
     "Un revisor corrige tus respuestas solo.", True),
    ("redes", "Redes", "redes",
     "Del modelo OSI al diagnóstico de red, con subneteo y VLSM paso a paso, ejercicios que se revisan solos y "
     "laboratorios para Packet Tracer.", True),
    ("auditoria-informatica", "Auditoría informática", "auditoria",
     "Planeación, evidencias, hallazgos, riesgos y controles, informe y ética. Con plantillas y una auditoría "
     "completa resuelta.", False),
    ("ciberseguridad-e-iso-27002", "Ciberseguridad e ISO/IEC 27002", "seguridad",
     "Principios, amenazas, riesgos, controles, contraseñas, respaldos e incidentes, con casos para resolver. "
     "La norma explicada con nuestras palabras.", False),
]

DIRECTOS = [
    ("Subneteo paso a paso", "redes/blob/main/03_Subneteo/teoria.md", "Redes"),
    ("VLSM con casos resueltos", "redes/blob/main/04_VLSM/teoria.md", "Redes"),
    ("Laboratorios de Packet Tracer", "redes/tree/main/laboratorios", "Redes"),
    ("JOINs con ejemplos", "sql-de-cero-a-avanzado/blob/main/05_JOINs/teoria.md", "SQL"),
    ("GROUP BY y agregaciones", "sql-de-cero-a-avanzado/blob/main/04_Funciones_de_agregacion_y_GROUP_BY/teoria.md", "SQL"),
    ("Plantilla de plan de auditoría", "auditoria-informatica/blob/main/plantillas/plan_de_auditoria.md", "Auditoría"),
    ("Una auditoría completa resuelta", "auditoria-informatica/blob/main/caso_resuelto/README.md", "Auditoría"),
    ("ISO 27002 explicada con casos", "ciberseguridad-e-iso-27002/blob/main/04_Controles_e_ISO_27002/teoria.md", "Ciberseguridad"),
    ("Qué hacer ante un incidente", "ciberseguridad-e-iso-27002/blob/main/07_Respuesta_a_incidentes/teoria.md", "Ciberseguridad"),
]

ICONOS = {
    "sql": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    "redes": '<rect x="9" y="2" width="6" height="5" rx="1"/><rect x="2" y="17" width="6" height="5" rx="1"/><rect x="16" y="17" width="6" height="5" rx="1"/><path d="M12 7v5M5 17v-3h14v3"/>',
    "auditoria": '<path d="M9 3h6l1 2h3v16H5V5h3z"/><path d="m9 13 2 2 4-4"/>',
    "seguridad": '<path d="M12 2 4 5v6c0 5 3.4 9.4 8 11 4.6-1.6 8-6 8-11V5z"/><path d="m9 12 2 2 4-4"/>',
    "recursos": '<path d="M4 19V5a2 2 0 0 1 2-2h14v16H6a2 2 0 0 0-2 2 2 2 0 0 0 2 2h14"/>',
}


def icono(nombre):
    return (f'<svg class="icono" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONOS[nombre]}</svg>')


def temas(repos, repo):
    texto = (repos / repo / "README.md").read_text(encoding="utf-8")
    filas = re.findall(r"^\| \[(\d{2}) ([^\]]+)\]\((\d{2}_[^)]+/teoria\.md)\)", texto, re.M)
    if not filas:
        sys.exit(f"{repo}: no encontré la tabla de temas en el README")
    return filas


RECURSOS = f"""      <article class="curso destacado">
    <header>""" + icono("recursos") + f"""<div><h3>Recursos gratis</h3><p class="cuenta">62 recursos</p></div></header>
    <p>Libros, cursos y herramientas para programación, bases de datos, redes, web, Excel, Git y la búsqueda de trabajo.
    Cada uno trae un ejercicio chico para probarlo el mismo día.</p>
    <a class="abrir" href="{ORG}/recursos">Abrir la lista</a>
  </article>"""


def main():
    repos = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "..").resolve()
    e = html.escape
    tarjetas, total = [RECURSOS], 0
    for repo, nombre, ico, desc, revisor in CURSOS:
        filas = temas(repos, repo)
        total += len(filas)
        items = "\n".join(
            f'          <li><a href="{ORG}/{repo}/blob/main/{ruta}"><span class="num">{n}</span>{e(t)}</a></li>'
            for n, t, ruta in filas)
        sello = '<span class="sello">Se corrige solo</span>' if revisor else ""
        tarjetas.append(f"""      <article class="curso">
        <header>{icono(ico)}<div><h3>{e(nombre)}</h3><p class="cuenta">{len(filas)} temas {sello}</p></div></header>
        <p>{e(desc)}</p>
        <details>
          <summary>Ver los temas</summary>
          <ol>
{items}
          </ol>
        </details>
        <a class="abrir" href="{ORG}/{repo}">Abrir el curso</a>
      </article>""")
    directos = "\n".join(
        f'      <li><a href="{ORG}/{ruta}"><span class="area">{e(area)}</span>{e(t)}</a></li>'
        for t, ruta, area in DIRECTOS)

    plantilla = (RAIZ / "herramientas" / "plantilla.html").read_text(encoding="utf-8")
    pagina = (plantilla.replace("{{TARJETAS}}", "\n".join(tarjetas))
              .replace("{{DIRECTOS}}", directos)
              .replace("{{TOTAL}}", str(total))
              .replace("{{ORG}}", ORG)
              .replace("{{SITIO}}", SITIO))
    (RAIZ / "index.html").write_text(pagina, encoding="utf-8", newline="\n")
    print(f"index.html listo: {len(CURSOS)} cursos, {total} temas")


if __name__ == "__main__":
    main()
