# SPEC.md — Programa HolaMundo

## 1. Descripción de la aplicación
**HolaMundo** es una aplicación básica cuyo propósito es mostrar un mensaje de saludo en pantalla. Se utiliza comúnmente como primer ejercicio al aprender un lenguaje de programación, ya que permite validar que el entorno de desarrollo está correctamente configurado.

La aplicación debe ser simple, rápida de ejecutar y sin dependencias complejas.

---

## 2. Requisitos funcionales

- **RF1:** El sistema debe mostrar el mensaje "Hola, Mundo" en la salida estándar (pantalla o consola).
- **RF2:** El programa debe ejecutarse sin errores.
- **RF3:** El programa debe finalizar automáticamente después de mostrar el mensaje.
- **RF4:** El mensaje debe mostrarse en texto plano.
- **RF5 (opcional):** El programa puede permitir personalizar el mensaje mediante entrada del usuario.
- **RF6 (opcional):** El sistema debe permitir la selección de idioma (Español, Inglés, Francés) para el mensaje de saludo.

---

## 3. Casos de uso

### Caso de uso 1: Mostrar mensaje por defecto
- **Actor:** Usuario  
- **Descripción:** El usuario ejecuta el programa y recibe el mensaje predeterminado.  

**Flujo principal:**
1. El usuario ejecuta la aplicación.
2. El sistema imprime "Hola, Mundo".
3. El programa termina.

---

### Caso de uso 2 (opcional): Mostrar mensaje personalizado
- **Actor:** Usuario  
- **Descripción:** El usuario introduce un nombre para personalizar el saludo.  

**Flujo principal:**
1. El usuario ejecuta la aplicación.
2. El sistema solicita un nombre.
3. El usuario introduce su nombre.
4. El sistema muestra "Hola, [Nombre]".
5. El programa termina.

---

### Caso de uso 3 (opcional): Selección de idioma
- **Actor:** Usuario  
- **Descripción:** El usuario elige el idioma en el que desea ver el saludo.  

**Flujo principal:**
1. El usuario ejecuta la aplicación con un parámetro o selección de idioma.
2. El sistema detecta la preferencia.
3. El sistema muestra el saludo en el idioma seleccionado (ej. "Hello, World" para inglés).
4. El programa termina.

---

## 4. Criterios de aceptación

### Para RF1
- **Dado** que el usuario ejecuta el programa  
- **Cuando** el programa inicia  
- **Entonces** debe mostrarse "Hola, Mundo" en pantalla  

### Para RF2
- **Dado** que el programa se ejecuta  
- **Entonces** no debe producir errores  

### Para RF3
- **Dado** que el mensaje ha sido mostrado  
- **Entonces** el programa debe finalizar automáticamente  

### Para RF5 (opcional)
- **Dado** que el usuario introduce un nombre  
- **Cuando** el sistema procesa la entrada  
- **Entonces** debe mostrarse "Hola, [Nombre]" correctamente  

### Para RF6 (opcional)
- **Dado** que el usuario especifica un idioma soportado  
- **Cuando** el programa se ejecuta  
- **Entonces** el mensaje mostrado debe coincidir con la traducción correspondiente (ej. "Bonjour, le Monde" para francés).