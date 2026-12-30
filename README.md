# 📚 Proyecto MongoDB – Gestión de Libros con Python, MongoDB y GitHub

## 📘 Descripción General

Este proyecto educativo aplica los fundamentos de bases de datos NoSQL mediante MongoDB y Python, utilizando la librería PyMongo para realizar operaciones de conexión, almacenamiento, consulta y manipulación de documentos.

El caso práctico utiliza una biblioteca como escenario de trabajo, con una base de datos llamada `biblioteca27` y una colección principal denominada `libros`. Se desarrollan operaciones CRUD, consultas avanzadas, manejo de arrays y documentos embebidos, creación de índices y procesos de agregación.

Además, se aplican buenas prácticas de desarrollo mediante Visual Studio Code, entornos virtuales, Git y GitHub para el control de versiones, y Jenkins para una integración continua básica.

## 🎯 Objetivo General

Desarrollar un proyecto práctico que permita comprender y aplicar operaciones fundamentales y avanzadas de MongoDB desde Python, integrando herramientas de desarrollo, control de versiones y automatización mediante Jenkins.

## 🛠️ Tecnologías y Herramientas

- Python
- PyMongo
- MongoDB Community Server
- MongoDB Atlas
- Python-dotenv
- Pandas
- Jupyter Notebook / JupyterLab
- Visual Studio Code
- Git y GitHub
- Jenkins

## 🗂️ Estructura del Proyecto

```text
TopicosBI-proyecto-mongodb/
│
├── data/
│   └── sample_data.json
│
├── notebook/
│   ├── connect.py
│   ├── inserts.py
│   ├── reads.py
│   ├── updates.py
│   ├── deletes.py
│   ├── advanced_queries.py
│   ├── aggregation_examples.py
│   └── indexes_and_perf.py
│
├── notebooks/
│   └── tutorial_mongodb.ipynb
│
├── .env.example
├── .gitignore
├── requirements.txt
├── Jenkinsfile
├── README.md
└── LICENSE
```

## ⚙️ Desarrollo del Proyecto

### 1. Preparación del entorno

Se prepara el espacio de trabajo en Visual Studio Code y se configura un entorno virtual de Python para mantener organizadas las dependencias. También se crean los archivos `.env`, `.env.example`, `.gitignore` y `requirements.txt`.

### 2. Conexión con MongoDB

Se establece la conexión desde Python utilizando PyMongo. El proyecto contempla dos alternativas:

- **MongoDB local:** conexión mediante `mongodb://localhost:27017`.
- **MongoDB Atlas:** conexión mediante la URI proporcionada por el servicio en la nube.

Las credenciales y cadenas de conexión se gestionan mediante variables de entorno para evitar publicar información privada en GitHub.

### 3. Creación de la base de datos y colección

Se utiliza la base de datos `biblioteca27` y la colección `libros`. MongoDB crea la colección cuando se realiza la primera inserción de documentos, si todavía no existe.

### 4. Inserción de documentos

Se registran documentos de libros utilizando:

- `insert_one()`: inserta un documento.
- `insert_many()`: inserta varios documentos.

Los documentos contienen información como título, autor, año de publicación, categorías, disponibilidad y datos de editoriales.

### 5. Consultas de documentos (READ)

Se recupera información mediante `find()` y `find_one()`. Se realizan consultas por autor, año de publicación e identificador, además de filtros con operadores de comparación.

### 6. Actualización de documentos (UPDATE)

Se modifican documentos mediante `update_one()`, `update_many()`, `replace_one()` y `bulk_write()`. Estas operaciones permiten actualizar campos específicos, modificar varios registros o reemplazar documentos completos.

### 7. Eliminación de documentos (DELETE)

Se aplican `delete_one()` y `delete_many()` para eliminar documentos según condiciones determinadas. También se estudia cómo vaciar una colección.

### 8. Consultas avanzadas

Se desarrollan consultas utilizando los operadores lógicos `$and`, `$or`, `$not` y `$nor`.

También se realizan consultas sobre arrays y documentos embebidos mediante `$all`, `$size`, `$elemMatch`, expresiones regulares y acceso a campos anidados.

Se complementa el trabajo con ordenamiento, límites, saltos y conteo de documentos mediante `sort()`, `limit()`, `skip()` y `count_documents()`.

### 9. Índices y rendimiento

Se crean y administran índices para comprender cómo pueden mejorar el rendimiento de las consultas. Se trabajan índices simples, compuestos, multikey y únicos. También se revisa la información de los índices y se consideran recomendaciones como utilizar `explain()` para analizar los planes de consulta.

### 10. Agregaciones

Se construyen pipelines de agregación para procesar y resumir documentos. Se utilizan las etapas y operadores:

- `$group`: agrupa documentos y calcula resultados.
- `$sort`: ordena los resultados.
- `$unwind`: separa los elementos de un array.
- `$lookup`: relaciona información de otra colección.
- `$project`: selecciona los campos que se mostrarán.

### 11. Integración con Git, GitHub y Jenkins

Se utiliza Git para registrar los cambios del proyecto y GitHub para alojar el repositorio.

Se configura un `Jenkinsfile` con un pipeline declarativo básico que contempla:

- **Checkout:** obtiene el código del repositorio.
- **Install:** prepara el entorno e instala las dependencias.
- **Run tests:** ejecuta las pruebas configuradas para el proyecto.

### 12. Notebook interactivo y datos de ejemplo

Se incorpora `notebooks/tutorial_mongodb.ipynb` como espacio de exploración interactiva. Incluye secciones para conexión, inserción, consultas, ejemplos de agregación y visualizaciones utilizando Pandas.

El archivo `data/sample_data.json` contiene documentos de ejemplo relacionados con libros y editoriales, que pueden utilizarse para cargar información mediante MongoDB o scripts de Python.

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd TopicosBI-proyecto-mongodb
```

### 2. Crear el entorno virtual

```bash
python -m venv myenv
```

### 3. Activar el entorno virtual

En Windows (PowerShell):

```powershell
.\myenv\Scripts\Activate.ps1
```

En Windows (CMD):

```cmd
myenv\Scripts\activate.bat
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar las variables de entorno

Crear el archivo `.env` tomando como referencia `.env.example` y completar los datos de conexión correspondientes.

Variables contempladas:

```env
MONGODB_URI=mongodb://localhost:27017
MONGODB_URI_ATLAS=
MONGODB_NAME=biblioteca27
```

No compartir el archivo `.env` ni publicar credenciales o contraseñas en GitHub.

### 6. Ejecutar los ejemplos

Por ejemplo, para ejecutar el script de inserción:

```bash
python notebook/inserts.py
```

Los demás ejemplos se pueden ejecutar desde sus respectivos archivos dentro de `notebook/`. El tutorial interactivo se abre desde Jupyter Notebook o JupyterLab.

### 7. Cargar datos de ejemplo (opcional)

El archivo `data/sample_data.json` incluye documentos de ejemplo para las colecciones `libros` y `editores` (con las claves `libros` y `editores`). Puedes cargarlos con un script Python usando `insert_many()`.

Ejemplo con Python (MongoDB local):

```bash
python -c "import json; from pymongo import MongoClient; d=json.load(open('data/sample_data.json', encoding='utf-8')); db=MongoClient('mongodb://localhost:27017')['biblioteca27']; db.libros.insert_many(d['libros']); db.editores.insert_many(d['editores']); print('Datos cargados')"
```

También puedes importar cada colección por separado con `mongoimport` si preparas un archivo JSON por colección (arreglo de documentos).

## 📌 Consideraciones

- Es necesario tener MongoDB Community Server instalado y en ejecución para utilizar la conexión local.
- Para utilizar MongoDB Atlas se debe configurar una URI válida y los permisos de acceso correspondientes.
- El archivo `.env` debe permanecer fuera del repositorio.
- Las operaciones de actualización y eliminación deben ejecutarse con filtros adecuados para evitar modificar o borrar documentos no deseados.
- Los ejemplos deben ejecutarse con la base de datos y colección configuradas en el archivo de entorno.

## 👨‍💻 Autor

Proyecto desarrollado con fines académicos para aplicar conocimientos de Python, MongoDB, bases de datos NoSQL, Git, GitHub y Jenkins.

**Autor:** PORTAL BACON JHEFERSON DANIEL
**Institución:** Universidad Nacional de Cajamarca
**Carrera:** Ingeniería de Sistemas
**Curso:** Tópicos Especiales en Inteligencia de Negocios
**Año:** 2026
