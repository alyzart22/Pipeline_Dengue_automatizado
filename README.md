# Dengue Data Integration Platform

### Plataforma de integración y visualización de datos genómicos,
### epidemiológicos y climáticos del dengue

**Desarrollo de la herrameinta : Dra. Alida Esmeralda Zárate Jiméne**  
**Investigación: Dra. Alida Esmeralda Zárate Jiméne y Dra. Blanca Itzelt Taboada Ramírez**  
Instituto de Biotecnología, Universidad Nacional Autónoma de México
(IBt-UNAM).
**Asesora del proyecto: Dra. Blanca Itzelt Taboada Ramírez**  
Instituto de Biotecnología, Universidad Nacional Autónoma de México
(IBt-UNAM).

## Descripción

Esta plataforma web interactiva forma parte del proyecto de investigación
posdoctoral:

**“Modelos de deep learning y de lenguaje para predecir la dispersión
geográfica y evolución de las variantes de dengue y otros virus
respiratorios a partir de datos genómicos y epidemiológicos”.**

La plataforma tiene como objetivo facilitar la integración, exploración
y visualización de datos genómicos, epidemiológicos y climáticos
asociados al virus del dengue (DENV), como parte del desarrollo de
herramientas computacionales para la vigilancia genómica y
epidemiológica.

El proyecto se encuentra en desarrollo activo. Los conjuntos de datos,
las funcionalidades y los módulos de visualización se actualizan
constantemente conforme avanza la investigación.

## Acceso a la plataforma

**Dashboard interactivo:**  
[https://alyzart22.github.io/Pipeline_Dengue_automatizado/](https://alyzart22.github.io/Pipeline_Dengue_automatizado/)

## Última actualización de los datos

**1 de diciembre de 2026**

## Fuentes de datos

### Datos genómicos

La plataforma permite seleccionar y explorar información procedente
de dos bases de datos genómicas:

- NCBI GenBank.
- GISAID.

Los conjuntos de datos incluyen información asociada a las secuencias
genómicas del virus del dengue, así como metadatos y resultados
del procesamiento bioinformático.

La información disponible incluye:

- Identificadores de acceso.
- País y división geográfica.
- Fecha de recolección.
- Longitud de las secuencias.
- Serotipos DENV-1, DENV-2, DENV-3 y DENV-4.
- Genotipos y linajes.
- Resultados del control de calidad mediante Nextclade.
- Distribución geográfica y temporal de los registros genómicos.
- Información filogenética.

El usuario puede seleccionar la fuente de datos de interés y explorar
interactivamente sus características mediante filtros y herramientas
de visualización.

### Datos epidemiológicos

Información epidemiológica del dengue en México correspondiente
a 2025, con resolución espacial estatal y temporal semanal.

Los indicadores disponibles incluyen:

- Casos confirmados.
- Dengue no grave (DNG).
- Dengue con signos de alarma (DCSA).
- Dengue grave (DG).
- Casos semanales y acumulados.
- Incidencia reportada.

### Datos climáticos

Información climática procedente de ERA5-Land, correspondiente
a México durante 2025, con una resolución espacial de 0.1°.

Las variables disponibles incluyen:

- Temperatura media.
- Temperatura mínima.
- Temperatura máxima.
- Precipitación acumulada.

Los datos climáticos pueden explorarse con resolución temporal
semanal y mensual.

## Visualización e integración de datos

La plataforma incorpora herramientas interactivas para explorar
la distribución geográfica, temporal y genética del dengue,
así como para visualizar conjuntamente variables climáticas
e indicadores epidemiológicos.

Los módulos climático y epidemiológico comparten filtros
geográficos y temporales, facilitando la exploración simultánea
de ambos conjuntos de datos.

La correspondencia temporal entre ambos conjuntos de datos
se encuentra actualmente en proceso de validación.
## Vista general de la plataforma

Las siguientes figuras ejemplifican los módulos, herramientas
de visualización y funcionalidades disponibles en el dashboard.

<p align="center">
  <img src="img/Fig_1.png" width="95%">
</p>

<p align="center">
  <img src="img/Fig_2.png" width="95%">
</p>

<p align="center">
  <img src="img/Fig_3.png" width="95%">
</p>

<p align="center">
  <img src="img/Fig_4.png" width="95%">
</p>

<p align="center">
  <img src="img/Fig_5.png" width="95%">
</p>

<p align="center">
  <img src="img/Fig_6.png" width="95%">
</p>

## Desarrollo y perspectivas

Esta plataforma constituye una herramienta de apoyo para la
integración de información multidimensional relacionada con
el dengue.

Entre las líneas de desarrollo futuro se contemplan:

- Actualización y ampliación de los conjuntos de datos.
- Integración de nuevas variables ambientales.
- Incorporación de información sobre movilidad humana.
- Integración de modelos de aprendizaje profundo.
- Desarrollo de modelos predictivos de dispersión geográfica.
- Análisis de la evolución de variantes virales.
- Extensión de la metodología a otros virus de interés
  epidemiológico.

## Estado del proyecto

Plataforma de investigación en desarrollo activo.

Los datos y resultados presentados tienen fines científicos
y exploratorios. Las funcionalidades y metodologías están
sujetas a revisión, validación y actualización continua.

El acceso y uso de los datos genómicos están sujetos a las
condiciones establecidas por sus respectivas fuentes de origen.

## Agradecimientos y financiamiento

Alida Zárate agradece la beca posdoctoral otorgada a través
del programa Estancias Posdoctorales por México de la Secretaría
de Ciencia, Humanidades, Tecnología e Innovación (SECIHTI),
en el marco del proyecto “Modelos de deep learning y de lenguaje
para predecir la dispersión geográfica y evolución de las
variantes de dengue y otros virus respiratorios a partir de
datos genómicos y epidemiológicos”.

Asimismo, agradecemos el apoyo brindado por el proyecto de
Ciencia Básica y de Frontera **CBF-2025-I-1026**,
“Vigilancia genómica de dengue y exploración del origen de
síndromes febriles no diagnosticados en regiones endémicas
mediante metagenómica”, financiado por la SECIHTI, y por
el proyecto PAPIIT **IN225126**, “Desarrollo e implementación
de vigilancia genómica del dengue en México”.