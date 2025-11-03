# 💄 Sistema de Control de Stock de Maquillaje

### 🧠 Descripción
Este programa permite gestionar el stock de productos de maquillaje de forma simple desde la consola, utilizando Programación Orientada a Objetos (POO) en Python.

### 🎯 Objetivo
Modelar una situación cotidiana (control de stock) aplicando clases, atributos, métodos, encapsulamiento y un menú interactivo.

### 🧩 Clases y funciones principales
- **Clase `Producto`**: representa un producto de maquillaje con nombre, precio y stock (encapsulado).
- **Clase `Inventario`**: gestiona una lista de productos, permite agregarlos, buscarlos y mostrarlos.
- **Menú principal**: permite al usuario interactuar con el sistema.

### ⚙️ Funcionalidades
1. Agregar productos nuevos.
2. Consultar el inventario completo.
3. Actualizar el stock (agregar o restar unidades).
4. Ver stock disponible de un producto específico.
5. Salir del sistema.

### 🧱 Encapsulamiento
El atributo `__cantidad` está protegido para evitar modificaciones directas y solo puede cambiarse mediante los métodos de la clase.

### ✅ Validaciones
- No se aceptan precios negativos ni strings vacíos.
- Se controla que no se reste más stock del disponible.

### 🧰 Requisitos
- Python 3.8 o superior.

### 🚀 Ejecución
```bash
python tp_integrador_poo.py
```

### 👩‍🏫 Autor
Trabajo realizado por **Lara Ailen Jofre**  
Materia: **POO Aplicada a la Realidad Cotidiana**  
Fecha de entrega: 28/10/2025  
Institución: EPBD Mahatma Gandhi  
Profesor/a: Florencia Saez
