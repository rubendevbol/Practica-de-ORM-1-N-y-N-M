# Practica de Libros con Flask y SQLAlchemy

Este proyecto es una practica de modelado y operaciones CRUD usando **Flask** y **Flask-SQLAlchemy** con una base de datos **SQLite**.

La aplicacion define una pequena libreria con:

- Autores
- Libros
- Generos
- Relacion muchos a muchos entre libros y generos

## Participacion TEM-742 - Modelado de BD con SQLAlchemy

Este proyecto cumple con el entregable de la practica de TEM-742:

1. Entidades modeladas:
- Libro: `id`, `titulo`, `anio`
- Autor: `id`, `nombre`, `nacionalidad`
- Genero: `id`, `nombre`

2. Relaciones implementadas:
- `Autor (1) -> (N) Libro`: un autor puede tener muchos libros.
- `Libro (N) -> (1) Autor`: cada libro pertenece a un solo autor.
- `Libro (N) <-> (M) Genero`: por medio de tabla intermedia `libro_genero`.

3. Funciones requeridas implementadas en `app.py`:
- `init_db()`
- `insertar_datos()`
- `consultar_datos()`
- `actualizar_datos()`
- `eliminar_datos()`

4. Datos minimos requeridos:
- Autores: 9 (minimo requerido: 3)
- Libros: 13 (minimo requerido: 5)
- Generos: 14 (minimo requerido: 4)

## Objetivo

Demostrar como:

- Crear modelos con SQLAlchemy
- Definir relaciones `1-N` y `N-N`
- Inicializar la base de datos
- Insertar datos de ejemplo
- Consultar datos relacionados
- Actualizar registros
- Eliminar registros con cascada

## Estructura del proyecto

- `app.py`: archivo principal con configuracion, modelos y funciones CRUD.
- `instance/`: carpeta donde SQLite guarda `libreria.db`.

## Modelos y relaciones

### `Autor`

- Campos: `id`, `nombre`, `nacionalidad`
- Relacion: un autor tiene muchos libros (`1-N`)
- Configurado con `cascade="all, delete-orphan"` para eliminar libros al borrar un autor.

### `Libro`

- Campos: `id`, `titulo`, `anio`, `autor_id`
- Relacion: pertenece a un autor (`N-1`)
- Relacion: puede tener varios generos (`N-N`)

### `Genero`

- Campos: `id`, `nombre`
- Relacion: puede tener varios libros (`N-N`)

### Tabla intermedia `libro_genero`

Implementa la relacion muchos a muchos entre `Libro` y `Genero`.

## Requisitos

- Python 3.10 o superior (recomendado)
- Flask
- Flask-SQLAlchemy

## Instalacion

1. Crear y activar entorno virtual (opcional, recomendado).
2. Instalar dependencias:

```bash
pip install flask flask-sqlalchemy
```

## Uso

El archivo `app.py` incluye funciones que puedes ejecutar comentando/descomentando llamadas dentro de `if __name__ == "__main__":`.

### 1. Crear base de datos

Descomenta:

```python
init_db()
```

Esto crea las tablas en SQLite.

### 2. Insertar datos de prueba

Descomenta:

```python
insertar_datos()
```

Carga autores, generos y libros de ejemplo.

### 3. Consultar datos

Descomenta:

```python
consultar_datos()
```

Muestra:

- Autores con sus libros
- Generos con sus libros

### 4. Actualizar un libro

La funcion:

```python
actualizar_datos()
```

Busca el libro con `id=5` y cambia su titulo a `TITULO ACTUALIZADO`.

### 5. Eliminar un autor

La funcion:

```python
eliminar_datos()
```

Busca el autor con `id=2`, lo elimina y, por cascada, borra sus libros asociados.

## Ejecucion

Desde la raiz del proyecto:

```bash
python app.py
```

## Notas importantes

- Si ejecutas `insertar_datos()` mas de una vez sin limpiar la BD, tendras datos duplicados.
- La base de datos se crea en `instance/libreria.db`.
- El proyecto esta orientado a consola (imprime resultados en terminal), no expone rutas web.

## Entrega en plataforma virtual

Debes subir:

1. URL del proyecto en GitHub.
2. PDF con:
- Capturas de pantalla de la ejecucion de cada funcion requerida.
- Explicacion breve de como se cumple cada requerimiento.

Sugerencia de evidencias para el PDF:

1. `init_db()` creando tablas.
2. `insertar_datos()` insertando registros.
3. `consultar_datos()` mostrando autores/libros y generos/libros.
4. `actualizar_datos()` cambiando el titulo de un libro.
5. `eliminar_datos()` eliminando autor y libros asociados por cascada.

## Posibles mejoras

- Agregar validaciones para evitar duplicados.
- Implementar consultas por filtros (autor, genero, anio).
- Exponer API REST con endpoints Flask.
- Separar modelos y logica en modulos (`models.py`, `services.py`).
