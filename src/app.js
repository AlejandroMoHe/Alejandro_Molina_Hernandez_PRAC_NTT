function obtenerSaludo(nombre) {
    if (!nombre || nombre.trim() === "") {
        return "Hola, Mundo";
    }

    return `Hola, ${nombre.trim()}`;
}

function mostrarSaludo() {
    const nombre = document.getElementById("nombre").value;
    const mensaje = obtenerSaludo(nombre);

    document.getElementById("mensaje").textContent = mensaje;
}