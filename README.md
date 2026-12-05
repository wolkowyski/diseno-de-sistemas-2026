# Diseño de Sistemas de Información 2026: prácticas

[![CI](https://github.com/wolkowyski/diseno-de-sistemas-2026/actions/workflows/ci.yml/badge.svg)](https://github.com/wolkowyski/diseno-de-sistemas-2026/actions/workflows/ci.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE.md)

Los diagramas que el grupo **HexaCode** hizo en las clases prácticas de **Diseño de Sistemas de Información** (UTN FRRe, Ingeniería en Sistemas de Información, comisión K3.1, 2026). Hay layouts y Warnier, diagramas de clases, de secuencia y de estados, realización de casos de uso con tarjetas CRC y patrones de diseño.

El trabajo integrador de la materia (TPI 1 y TPI 2 sobre el gimnasio SquatGym) está en otro repositorio, junto con la aplicación que lo implementa: [squatgym-manager/docs/diseno-2026](https://github.com/wolkowyski/squatgym-manager/tree/main/docs/diseno-2026).

Trabajo del grupo **HexaCode**, del que formé parte (Braian Wolkowyski).

## Cómo ver los diagramas

Son archivos de [draw.io](https://www.drawio.com/). El enlace **Ver** de cada fila los abre en el visor web de diagrams.net, que lee el archivo directamente de este repositorio: no hace falta instalar nada. Para editarlos, descargalos y abrilos en <https://app.diagrams.net> o en draw.io de escritorio.

Los diagramas se publican sin las imágenes que tenían pegadas los archivos de trabajo (fotos del pizarrón, capturas de las guías y de conversaciones). Quedaron los diagramas del grupo y las notas técnicas que se tomaron al resolverlos; las llaves del Warnier, que eran imágenes, se rehicieron con la forma de llave de draw.io. [`verificar.py`](verificar.py) comprueba en cada push que todos los archivos se abran y que ninguno tenga imágenes.

Todos los diagramas en PDF, una página por hoja, están en la [última release](https://github.com/wolkowyski/diseno-de-sistemas-2026/releases/latest) (`diagramas-pdf.zip`). Los exporta la CI con draw.io desktop.

## Algunos diagramas

| Clases: Las Leonas del Sur (unidad 5) | Clases: laboratorio CliLab (unidad 2) |
|---|---|
| ![Diagrama de clases de Las Leonas del Sur](capturas/las-leonas-clases.png) | ![Diagrama de clases de CliLab](capturas/clilab-clases.png) |
| **Estados: teléfono (unidad 4)** | **Factory Method: feeds (unidad 6)** |
| ![Máquina de estados del teléfono con un estado compuesto](capturas/telefono-estados.png) | ![Jerarquía de feeds para el Factory Method](capturas/feeds-factory-method.png) |

Las imágenes salen de los mismos `.drawio` con [`exportar.sh`](exportar.sh). Las hojas más grandes, como las de secuencia y realización de casos de uso, son lienzos de trabajo con varios ejercicios y notas; se leen mejor en el visor o en el PDF.

## Primer cuatrimestre

### 1. Layout y diagrama de Warnier

| Archivo | Qué resuelve | Hojas | Abrir |
|---|---|---|---|
| [`warnier-productos-mas-vendidos.drawio`](1-layout-y-warnier/warnier-productos-mas-vendidos.drawio) | Warnier del informe "productos más vendidos por tipo de pintura, ordenado por localidad" de una distribuidora de pinturas, con el corte por localidad y por tipo | 1 | [Ver](https://viewer.diagrams.net/?nav=1#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fwolkowyski%2Fdiseno-de-sistemas-2026%2Fmain%2F1-layout-y-warnier%2Fwarnier-productos-mas-vendidos.drawio) |

### 2. Diagrama de clases

| Archivo | Qué resuelve | Hojas | Abrir |
|---|---|---|---|
| [`ejercicios.drawio`](2-diagrama-de-clases/ejercicios.drawio) | Librería, empresa de colectivos de larga distancia (con el código de las clases), club deportivo, consorcio con expensas y unidades funcionales, y la óptica Sun con facturas y líneas | 5 | [Ver](https://viewer.diagrams.net/?nav=1#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fwolkowyski%2Fdiseno-de-sistemas-2026%2Fmain%2F2-diagrama-de-clases%2Fejercicios.drawio) |
| [`clilab.drawio`](2-diagrama-de-clases/clilab.drawio) | Laboratorio de análisis clínicos CliLab: pacientes, análisis y profesionales que los solicitan | 1 | [Ver](https://viewer.diagrams.net/?nav=1#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fwolkowyski%2Fdiseno-de-sistemas-2026%2Fmain%2F2-diagrama-de-clases%2Fclilab.drawio) |

### 3. Diagrama de secuencia

| Archivo | Qué resuelve | Hojas | Abrir |
|---|---|---|---|
| [`ejercicios.drawio`](3-diagrama-de-secuencia/ejercicios.drawio) | Transferencia entre cuentas de un banco (con autenticación y fragmentos alt y ref) y, del club de hockey "Las Leonas del Sur", modificar el número de camiseta de una jugadora con búsqueda indexada | 2 | [Ver](https://viewer.diagrams.net/?nav=1#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fwolkowyski%2Fdiseno-de-sistemas-2026%2Fmain%2F3-diagrama-de-secuencia%2Fejercicios.drawio) |

## Segundo cuatrimestre

### 4. Máquina de estados

| Archivo | Qué resuelve | Hojas | Abrir |
|---|---|---|---|
| [`maquinas-de-estados.drawio`](4-maquina-de-estados/maquinas-de-estados.drawio) | Máquina expendedora (selección, pago con monedas, entrega y devolución), teléfono (colgado, marcando, llamando, hablando) y una publicación que pasa por revisión, con estados compuestos y condiciones de guarda | 1 | [Ver](https://viewer.diagrams.net/?nav=1#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fwolkowyski%2Fdiseno-de-sistemas-2026%2Fmain%2F4-maquina-de-estados%2Fmaquinas-de-estados.drawio) |

### 5. Realización de casos de uso

Cada ejercicio sigue el orden de la guía: descripción del caso de uso, diagrama de clases, tarjetas CRC y diagrama de secuencia, con clases de interfaz (UI), de control (CTRL) y de entidad.

| Archivo | Qué resuelve | Hojas | Abrir |
|---|---|---|---|
| [`ejercicios.drawio`](5-realizacion-de-casos-de-uso/ejercicios.drawio) | Consultar resultados de evaluaciones docentes, sacar turno en un taller (con el Registro Nacional del Automotor como actor secundario), armar la hoja de ruta de una fábrica de muebles, evaluación semestral de empleados, Las Leonas y reasignar tickets de soporte | 10 | [Ver](https://viewer.diagrams.net/?nav=1#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fwolkowyski%2Fdiseno-de-sistemas-2026%2Fmain%2F5-realizacion-de-casos-de-uso%2Fejercicios.drawio) |
| [`consultar-resultados.drawio`](5-realizacion-de-casos-de-uso/consultar-resultados.drawio) | Consultar resultados: clases, camino estándar y modelo de tarjetas CRC | 2 | [Ver](https://viewer.diagrams.net/?nav=1#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fwolkowyski%2Fdiseno-de-sistemas-2026%2Fmain%2F5-realizacion-de-casos-de-uso%2Fconsultar-resultados.drawio) |
| [`las-leonas-diagrama-de-clases.drawio`](5-realizacion-de-casos-de-uso/las-leonas-diagrama-de-clases.drawio) | Diagrama de clases de Las Leonas del Sur: club, categoría, jugadora, registro de temporada y pago | 1 | [Ver](https://viewer.diagrams.net/?nav=1#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fwolkowyski%2Fdiseno-de-sistemas-2026%2Fmain%2F5-realizacion-de-casos-de-uso%2Flas-leonas-diagrama-de-clases.drawio) |

### 6. Patrones de diseño

| Archivo | Qué resuelve | Hojas | Abrir |
|---|---|---|---|
| [`feeds-factory-method.drawio`](6-patrones/feeds-factory-method.drawio) | Un concentrador de contenidos que recibe feeds en XML y JSON y después en HTML, Atom, RSS, RDF y texto | 1 | [Ver](https://viewer.diagrams.net/?nav=1#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fwolkowyski%2Fdiseno-de-sistemas-2026%2Fmain%2F6-patrones%2Ffeeds-factory-method.drawio) |

Se eligió **Factory Method** porque hay que crear distintos tipos de feed según su formato: el patrón define una forma común de crearlos y deja a cada subclase la creación de su tipo. Agregar un formato nuevo es agregar una subclase, sin tocar las que ya existen.

## Cómo se verifica y se exporta

```mermaid
flowchart LR
    D["archivos .drawio"] --> V["verificar.py<br/>XML válido, hojas con formas,<br/>sin imágenes"]
    T["tests del verificador"] --> V
    D --> E["exportar.sh<br/>draw.io desktop + Xvfb"]
    E --> P["PDF por archivo<br/>(una página por hoja)"]
    E --> C["capturas del README"]
    P --> R["release: diagramas-pdf.zip<br/>+ SHA256SUMS"]
```

```bash
py verificar.py          # en Linux: python3 verificar.py
py -m unittest -v        # tests del verificador
sh exportar.sh           # Linux con draw.io desktop, xvfb y poppler-utils; deja los PDF en salida/
```

El CI corre el lint, los tests y el verificador en cada push. El workflow [`release.yml`](.github/workflows/release.yml) instala draw.io desktop desde su paquete oficial, verifica el SHA256, exporta los PDF en cada PR y, con una etiqueta `v*`, los publica en un borrador de release.

## Límites

- **Son prácticas de clase, no entregas pulidas.** Varios archivos son lienzos de trabajo: tienen más de una versión del mismo ejercicio, notas del grupo y de la clase, y algunos errores de tipeo. Se publican así a propósito.
- **El patrón está dibujado a medias.** El diagrama de Factory Method muestra la jerarquía de productos (`Feed` y sus subclases), pero no las clases creadoras.
- **El verificador no valida UML.** Comprueba que cada archivo se abra, que no tenga imágenes y que ninguna hoja esté vacía. No revisa si las relaciones, las multiplicidades o los mensajes son correctos.
- **Los enlaces Ver apuntan a `main`.** Muestran siempre la última versión. Para una versión fija están los PDF de cada release.

## Licencia

Los diagramas son del grupo HexaCode y se publican con licencia [CC BY 4.0](LICENSE.md): se pueden usar y adaptar citando al grupo. Los enunciados de los ejercicios son de la cátedra de Diseño de Sistemas de Información de la UTN FRRe.

---

Parte del portafolio de [Braian Wolkowyski](https://github.com/wolkowyski).
