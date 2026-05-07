# 🌍 HolaMundo Web App

Aplicación web sencilla desarrollada en JavaScript que permite mostrar saludos personalizados en diferentes idiomas.

El proyecto forma parte de una práctica técnica y está diseñado para demostrar conceptos básicos de:

* Manipulación del DOM
* Funciones en JavaScript
* Internacionalización básica (i18n)
* Interacción con formularios
* Estructura simple de proyecto frontend

---

# 📋 Características

✅ Mostrar saludo por defecto

✅ Personalizar el saludo con un nombre

✅ Seleccionar idioma:

* Español 🇪🇸
* Inglés 🇬🇧
* Francés 🇫🇷

✅ Interfaz web ligera y fácil de ejecutar

---

# 🛠️ Tecnologías utilizadas

* HTML5
* JavaScript Vanilla
* Node.js
* Serve (para levantar servidor local)

---

# 📁 Estructura del proyecto

```bash
.
├── src/
│   ├── app.js
│   └── index.html
├── tests/
│   └── test_app.py
├── package.json
├── SPEC.md
└── README.md
```

---

# 🚀 Instalación y ejecución

## 1. Clonar el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
```

## 2. Entrar en el proyecto

```bash
cd "NTT DATA"
```

## 3. Instalar dependencias

```bash
npm install
```

## 4. Ejecutar la aplicación

```bash
npm start
```

La aplicación quedará disponible en:

```bash
http://localhost:3000
```

---

# 💻 Uso

1. Introducir un nombre (opcional)
2. Seleccionar el idioma
3. Pulsar el botón para mostrar el saludo

### Ejemplos

| Idioma        | Resultado         |
| ------------- | ----------------- |
| Español       | Hola, Mundo       |
| Inglés        | Hello, World      |
| Francés       | Bonjour, le Monde |
| Personalizado | Hola, Alejandro   |

---

# ⚙️ Funcionalidad principal

La lógica principal se encuentra en:

```javascript
obtenerSaludo(nombre, idioma)
```

Esta función:

* Obtiene el saludo según el idioma seleccionado
* Permite personalizar el nombre
* Usa un mensaje por defecto cuando no hay nombre

---

# 🧪 Testing

El proyecto incluye una carpeta de pruebas:

```bash
/tests
```

Actualmente el script de test está preparado para futuras ampliaciones.

Ejecutar:

```bash
npm test
```

---

# 📄 Especificación funcional

El archivo `SPEC.md` contiene:

* Requisitos funcionales
* Casos de uso
* Criterios de aceptación

---

# 📌 Posibles mejoras

* Añadir más idiomas
* Mejorar estilos CSS
* Añadir persistencia de preferencias
* Incorporar tests unitarios reales en JavaScript
* Convertirlo en una SPA moderna

---

# 👨‍💻 Autor

Alejandro Molina Hernández

---

# 📜 Licencia

Proyecto educativo y de práctica.
