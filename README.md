# Videoclub: búsqueda segura en Django

Catálogo de películas con búsqueda por título que muestra cómo prevenir **inyección SQL** y **XSS** con tres medidas:

1. **Validación de entradas** en el servidor (`peliculas/forms.py`).
2. **Consulta parametrizada** (`peliculas/consultas.py`).
3. **Escapado de datos en HTML** (`peliculas/templates/peliculas/buscar.html`).

La investigación, el diagrama del recorrido del dato, las fuentes y la tabla de pruebas están en [`docs/DOCUMENTACION.md`](docs/DOCUMENTACION.md).

## Estructura

```
manage.py   requirements.txt   README.md
videoclub/     configuración del proyecto
peliculas/     app: models, forms, consultas, views, tests, fixtures, templates, static
pruebas/       postman_collection.json, registrar_pruebas.py
docs/          DOCUMENTACION.md
capturas/      evidencias (.png) y LEEME.md con la lista de capturas
```

## Instalación y ejecución

Requiere Python 3.10 o superior.

```bash
# 1. Entorno virtual
python -m venv venv
venv\Scripts\activate            # Windows
# source venv/bin/activate       # macOS / Linux

# 2. Dependencias
pip install -r requirements.txt

# 3. Base de datos
python manage.py migrate

# 4. Datos de prueba (9 películas)
python manage.py loaddata peliculas

# 5. Servidor
python manage.py runserver
```

Abre <http://127.0.0.1:8000/> (redirige a `/catalogo/`).
Panel de administración opcional: `python manage.py createsuperuser` y luego <http://127.0.0.1:8000/admin/>.

## Cómo reproducir las pruebas

**Pruebas automáticas (18):**

```bash
python manage.py test
```

**Tabla entrada / esperado / observado contra la base real:**

```bash
python manage.py shell < pruebas/registrar_pruebas.py
```

**Con el formulario o con Postman:** importa `pruebas/postman_collection.json` (9 peticiones GET) o abre las URL de `capturas/LEEME.md` en el navegador.

| Prueba | Qué escribir en «Título» | Resultado esperado |
|---|---|---|
| Entrada válida | `Roma` | 1 película |
| Entrada inválida | (vacío) / 81 letras `a` / `roma=1` | Mensaje de validación y no se consulta la base |
| Con coincidencias | `Ocean's`, `¿Quién engañó`, `Pain & Gain` | La película correspondiente |
| Sin coincidencias | `Harry Potter` | «Ninguna película coincide con esa búsqueda.» |
| Escapado | `<b>Hola</b> & adiós` | Se ve como texto; en el inspector aparece `&lt;b&gt;Hola&lt;/b&gt; &amp; adiós` |
| Inyección SQL | `'; DROP TABLE peliculas_pelicula; --` | 0 resultados; la tabla conserva sus 9 registros |

## Notas

- `DEBUG = True` y la `SECRET_KEY` de `settings.py` son solo para esta práctica; no usar así en producción.
- La carpeta `venv/` no se incluye en la entrega: se recrea con los pasos de arriba.
