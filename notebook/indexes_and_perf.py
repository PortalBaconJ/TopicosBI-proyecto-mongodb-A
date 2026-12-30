# ==========================================
# 12. Índices y rendimiento
# ==========================================

# notebook/indexes_and_perf.py
from connect import db, db_atlas
libros = db.libros
libros_atlas = db_atlas.libros

# Crear índice simple
libros.create_index('titulo')
libros_atlas.create_index('titulo')

# Índice compuesto
libros.create_index([('autor', 1), ('anio', -1)])
libros_atlas.create_index([('autor', 1), ('anio', -1)])

# Índice en array (multikey) - MongoDb lo crea automáticamente si indexas un campo array
libros.create_index('categorias')
libros_atlas.create_index('categorias')

# Índice único
libros.create_index('isbn', unique=True, sparse=True)
libros_atlas.create_index('isbn', unique=True, sparse=True)

# Eliminar índice
libros.drop_index('titulo_1')
libros_atlas.drop_index('titulo_1')

# Obtener índices
print(libros.index_information())
print(libros_atlas.index_information())
