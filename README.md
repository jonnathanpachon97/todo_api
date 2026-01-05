# 📝 ToDo API – FastAPI

API REST profesional para gestión de tareas (ToDo), desarrollada con **FastAPI**, **SQLAlchemy**, **pytest** y preparada para **Docker**.
Este proyecto está pensado como **ejercicio real de backend** y como **pieza de portafolio**.

---

## 🚀 Características

* Crear tareas
* Listar tareas
* Marcar tareas como completadas
* Persistencia con SQLite
* Tests automáticos con pytest
* Estructura profesional

---

## 🛠️ Tecnologías usadas

* Python 3.14+
* FastAPI
* SQLAlchemy
* Pydantic
* Uvicorn
* Pytest
* Docker

---

## 📂 Estructura del proyecto

```
todo_api/
├── app/
│   ├── main.py          # Punto de entrada de la API
│   ├── database.py      # Configuración de la base de datos
│   ├── models.py        # Modelos SQLAlchemy
│   ├── schemas.py       # Esquemas Pydantic
│   └── routes.py        # Endpoints
├── tests/
│   └── test_tasks.py    # Tests de la API
├── Dockerfile
├── requirements.txt
├── pytest.ini
├── tasks.db
└── README.md
```

---

## ⚙️ Instalación y ejecución local

### 1️⃣ Clonar el repositorio

```bash
git clone https://github.com/jonnathanpachon97/todo_api.git
cd todo_api
```

### 2️⃣ Crear entorno virtual

```bash
python -m venv venv
source venv/Scripts/activate   # Windows Git Bash
```

### 3️⃣ Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4️⃣ Ejecutar la aplicación

```bash
uvicorn app.main:app --reload
```

La API estará disponible en:

```
http://127.0.0.1:8000
```

Documentación automática:

* Swagger UI → [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* ReDoc → [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🧪 Ejecutar tests

```bash
pytest -v
```

Salida esperada:

```
3 passed in Xs
```

---

## 📌 Endpoints principales

### Crear tarea

```http
POST /tasks
```

Body:

```json
{
  "title": "Aprender FastAPI"
}
```

---

### Listar tareas

```http
GET /tasks
```

---

### Completar tarea

```http
PUT /tasks/{task_id}/complete
```

---

## 🐳 Ejecutar con Docker

### Construir imagen

```bash
docker build -t todo_api .
```

### Ejecutar contenedor

```bash
docker run -p 8000:8000 todo_api
```

---

## 🧠 Buenas prácticas aplicadas

* Separación de responsabilidades
* Tests automatizados
* Tipado con Pydantic
* Convenciones REST
* Preparado para CI/CD

---

## 📈 Próximas mejoras

* Autenticación (JWT)
* Base de datos PostgreSQL
* Docker Compose
* CI con GitHub Actions

---

## 👨‍💻 Autor

**Jonnathan Pachon**
Backend Developer – Python / FastAPI

---

⭐ Si este proyecto te parece útil, ¡no olvides darle una estrella!
