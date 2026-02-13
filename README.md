# 🛒 Módulo 4 – Ecommerce CLI con POO y Roles

## 📌 Descripción del Proyecto

Aplicación de consola desarrollada en Python que simula un Ecommerce utilizando Programación Orientada a Objetos (POO).

El sistema implementa:

- Clases, atributos y métodos
- Herencia para diferenciar roles
- Composición entre objetos
- Manejo de excepciones (incluye excepción personalizada)
- Escritura de archivos de texto para persistencia básica

---

## 🎯 Propósito

Reestructurar el ecommerce desarrollado en el Módulo 3 utilizando un diseño orientado a objetos más robusto, incorporando:

- Rol ADMIN
- Rol CLIENTE
- Manejo de errores controlado
- Registro de compras en archivo

---

## 🏗️ Diseño Orientado a Objetos

### Clases principales

- `Producto`
- `Catalogo`
- `Carrito`
- `Usuario` (clase base)
- `Admin` (hereda de Usuario)
- `Cliente` (hereda de Usuario)
- `Aplicacion` (control principal del sistema)

---

## 🔁 Herencia

Se implementa herencia simple:

