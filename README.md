    # Comandos base de datos

- **Crear migración:**

```bash
alembic revision --autogenerate -m "<mensaje_migracion>"
```

- **Correr una migración:**

```bash
alembic upgrade heads
```

- **Volver atrás una migración:**

```bash
alembic downgrade -1
```

- **Revertir todas las migraciones:**

```bash
alembic downgrade base
```

- **Mostrar el historial de migraciones:**

```bash
alembic history
```

- **Ver el estado actual de las migraciones:**

```bash
alembic current
```

- **Revisar diferencias entre los modelos y la base de datos:**

```bash
alembic check --autogenerate
```

- **Crear una migración vacía:**

```bash
alembic revision -m "<mensaje_migracion>"
```

- **Listar los encabezados de las migraciones actuales:**

```bash
alembic heads
```

- **Realizar el merge entre las migraciones para resolver inconsistencias:**

```bash
alembic merge -m "<mensaje_migracion>" <id_encabezado_1> <id_encabezado_2>
```

Con los comandos mencionados anteriormente se pueden realizar las totalidad de las acciones necesarias en la base de datos propiamente dicha.

Por hacer:

- Crear una talba de categorias
- Revisar bien las columnas de las tablas y las relaciones
- Crear una tabla usuarios
- Crear una tabla talles
- Crear una tabla estados
