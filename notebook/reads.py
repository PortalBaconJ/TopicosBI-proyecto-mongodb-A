# notebook/reads.py
from connect import db, db_atlas
from bson.objectid import ObjectId

libros = db.libros
libros_atlas = db_atlas.libros

# Encontrar todos
for doc in libros.find():
    print(doc)
for doc in libros_atlas.find():
    print(doc)

# Filtrar por autor
for doc in libros.find({'autor': 'Gabriel García Márquez'}):
    print(doc['titulo'], doc['anio'])
for doc in libros_atlas.find({'autor': 'Gabriel García Márquez'}):
    print(doc['titulo'], doc['anio'])

# Operadores de comparación
# Mayor o igual a 1950
for doc in libros.find({'anio': {'$gte': 1950}}):
    print(doc['titulo'], doc['anio'])
for doc in libros_atlas.find({'anio': {'$gte': 1950}}):
    print(doc['titulo'], doc['anio'])

# Buscar por ObjectId
_example_id = ObjectId('000000000000000000000000')  # reemplaza
# libros.find_one({'_id': _example_id})
# libros_atlas.find_one({'_id': _example_id})