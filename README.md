# Derechos son tuyos · Entrega 5

Webapp educativa de Joxanniel Irizarry para estudiantes de escuela superior de Puerto Rico. Rediseña la experiencia de la serie «Derechos. Son tuyos. Defiéndelos.» como un recorrido por siete lugares. Cada parada presenta un caso de práctica con retroalimentación, el video original y dos versiones de la guía educativa.

La [ficha obligatoria](documentos/Ficha_obligatoria_Webapp_Entrega_5.docx) recoge las decisiones de experiencia de usuario. El [boceto](documentos/Boceto_recorrido.png) muestra inicio, mapa, parada y cierre.

## Ejecutar

Con Python 3.12, desde la raíz del proyecto:

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Publicar

1. Crea un repositorio **público** llamado `derechos-son-tuyos` en GitHub. Sube el **contenido** de esta carpeta a la raíz en la rama `main`, incluyendo `.streamlit/config.toml`.
2. En [Streamlit Community Cloud](https://share.streamlit.io/), inicia sesión, conecta GitHub y selecciona **Create app**.
3. Selecciona el repositorio de tu cuenta, rama `main` y archivo `app.py`. Elige Python 3.12 en las opciones avanzadas y pulsa **Deploy**.
4. Abre la dirección pública que genera Streamlit en una ventana privada y comprueba que el recorrido carga. Ese es el enlace para entregar.

[Documentación de Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)

## Fuentes y créditos

- [Serie original de Espacios Abiertos y el Centro de Periodismo Investigativo](https://espaciosabiertos.org/derecho-a-tener-derechos-2/). La app enlaza los siete videos y catorce PDF oficiales. Los materiales originales permanecen en los servicios de sus titulares.
- [Cabecera de la serie](https://espaciosabiertos.org/wp-content/uploads/header-derechos.jpg) y [logotipo de Espacios Abiertos](https://espaciosabiertos.org/wp-content/uploads/logo.png), publicados por Espacios Abiertos.
- Logotipo del CPI publicado en una [visualización del medio](https://periodismoinvestigativo.com/2022/01/construction-permit-approvals-for-coastal-projects-fast-pierluisi/). [Archivo original](https://public.flourish.studio/uploads/23c81bfc-2a44-49fa-b437-c622ccd4d004.png).
- Mapa, casos y preguntas de la adaptación académica. Se utilizó ChatGPT para organizar el contenido, programar la aplicación, preparar el mapa, revisar los casos y probar el recorrido.

El progreso y las reflexiones se mantienen durante la sesión. La webapp no requiere una cuenta ni pide datos personales. YouTube y los enlaces externos se rigen por sus propios servicios.
