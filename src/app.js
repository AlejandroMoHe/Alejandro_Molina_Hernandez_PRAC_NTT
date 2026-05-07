function obtenerSaludo(nombre, idioma = "es") {
    const saludos = {
        es: "Hola",
        en: "Hello",
        fr: "Bonjour"
    };

    const mundos = {
        es: "Mundo",
        en: "World",
        fr: "le Monde"
    };

    const base = saludos[idioma] || "Hola";
    const mundo = mundos[idioma] || "Mundo";

    if (!nombre || nombre.trim() === "") {
        return `${base}, ${mundo}`;
    }

    nombre = nombre.trim();

    return `${base}, ${nombre}`;
}

function mostrarSaludo() {
    const nombre = document.getElementById("nombre").value;
    const idioma = document.getElementById("idioma").value;

    const mensaje = obtenerSaludo(nombre, idioma);

    document.getElementById("mensaje").textContent = mensaje;
}