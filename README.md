# tareainventario# 📦 Sistema de Gestión de Pedidos e Inventario

Este proyecto es una aplicación de consola en Python diseñada para gestionar el inventario y los pedidos de un negocio (por ejemplo, una ferretería). Permite realizar operaciones CRUD (Crear, Leer, Actualizar, Eliminar) tanto para los productos en stock como para las solicitudes de los clientes.

## 🚀 Funcionalidades

El sistema está dividido en dos módulos principales y operado a través de un menú interactivo:

![Menu](image.png)

**Módulo de Inventario:**

- **Registrar:** Añade nuevos productos con nombre, precio unitario y cantidad en stock.
  ![registrar producto](image-1.png)
- **Mostrar:** Visualiza el catálogo completo de productos disponibles.
  ![Mostrar producto](image-2.png)
- **Editar:** Modifica los detalles de un producto existente.
  ![Editar producto](image-3.png)
- **Eliminar:** Retira un producto del catálogo.
  ![Eliminar producto](image-4.png)
  **Módulo de Pedidos:**

- **Registrar:** Crea un nuevo pedido verificando automáticamente la disponibilidad de stock y calculando el total a pagar.
  ![Registrar pedido](image-5.png)
- **Mostrar:** Despliega el historial de pedidos realizados.
  ![Mostrar pedidos](image-6.png)
- **Editar:** Permite corregir el nombre del cliente en un pedido.
  ![Editar pedido](image-7.png)
- **Eliminar/Cancelar:** Anula un pedido y devuelve automáticamente el stock al inventario.
  ![Eliminar pedido](image-8.png)

## 🛠️ Tecnologías y Estructuras Utilizadas

- **Lenguaje:** Python 3
- **Estructuras de datos:** Listas y Diccionarios (Base de datos en memoria).
- **Paradigma:** Programación estructurada y modular (uso de funciones y procedimientos globales).

## 💻 Cómo ejecutar el proyecto

1. Asegúrate de tener Python instalado en tu sistema.
2. Clona este repositorio o descarga el archivo `gestion_pedidos.py`.
3. Abre una terminal en la ruta donde se encuentra el archivo.
4. Ejecuta el siguiente comando:

   ```bash
   python gestion_pedidos.py
   ```
