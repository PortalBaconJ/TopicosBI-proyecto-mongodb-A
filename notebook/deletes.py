# notebook/deletes.py
from connect import db, db_atlas

libros = db.libros
libros_atlas = db_atlas.libros

# delete_one
res = libros.delete_one({ 'titulo': 'Algún título' })
print(res.deleted_count)
libros_atlas.delete_one({ 'titulo': 'Algún título' })

# delete_many (ejemplo eliminar donde stock=0)
res2 = libros.delete_many({'stock': {'$lte': 0}})
print('Eliminados:', res2.deleted_count)
libros_atlas.delete_many({'stock': {'$lte': 0}})

# Vaciar colección
res3 = libros.delete_many({})
print('Total eliminados:', res3.deleted_count)
libros_atlas.delete_many({})