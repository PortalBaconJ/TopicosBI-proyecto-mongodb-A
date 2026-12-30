# ==========================================
# 9. Consultas avanzadas: operadores lógicos (and, or, not, nor)
# ==========================================

# notebook/advanced_queries.py
from connect import db, db_atlas
libros = db.libros
libros_atlas = db_atlas.libros

# $and implícito
for doc in libros.find({'autor': 'Cervantes', 'anio': {'$lte': 1615}}):
    print(doc)
for doc in libros_atlas.find({'autor': 'Cervantes', 'anio': {'$lte': 1615}}):
    print(doc)

# $or
for doc in libros.find({'$or': [{'autor': 'Cervantes'}, {'anio': {'$gte': 1900}}]}):
    print(doc)
for doc in libros_atlas.find({'$or': [{'autor': 'Cervantes'}, {'anio': {'$gte': 1900}}]}):
    print(doc)

# $not
for doc in libros.find({'anio': {'$not': {'$gte': 2000}}}):
    print(doc)
for doc in libros_atlas.find({'anio': {'$not': {'$gte': 2000}}}):
    print(doc)

# $nor
for doc in libros.find({'$nor': [{'anio': {'$lt': 1500}}, {'stock': 0}] } ):
    print(doc)
for doc in libros_atlas.find({'$nor': [{'anio': {'$lt': 1500}}, {'stock': 0}] } ):
    print(doc)

# ==========================================
# 10. CONSULTAS EN ARRAYS Y DOCUMENTOS EMBEBIDOS
# ==========================================

# $all: contiene todos los valores indicados
for doc in libros.find({'categorias': {'$all': ['novela']}}):
    print(doc['titulo'])
for doc in libros_atlas.find({'categorias': {'$all': ['novela']}}):
    print(doc['titulo'])

# $size: arrays con longitud exacta de 2
for doc in libros.find({'categorias': {'$size': 2}}):
    print(doc['titulo'])
for doc in libros_atlas.find({'categorias': {'$size': 2}}):
    print(doc['titulo'])

# $elemMatch: buscar dentro de un array
for doc in libros.find({
    'reseñas': {
        '$elemMatch': {
            'usuario': 'juan',
            'puntos': {'$gte': 4}
        }
    }
}):
    print(doc['titulo'])
for doc in libros_atlas.find({
    'reseñas': {
        '$elemMatch': {
            'usuario': 'juan',
            'puntos': {'$gte': 4}
        }
    }
}):
    print(doc['titulo'])

# Documentos embebidos
# Buscar por nombre de editorial
for doc in libros.find({'editorial.nombre': 'Secker & Warburg'}):
    print(doc['titulo'])
for doc in libros_atlas.find({'editorial.nombre': 'Secker & Warburg'}):
    print(doc['titulo'])

# Expresiones regulares
# Buscar títulos que empiecen con "La"
for doc in libros.find({'titulo': {'$regex': '^La', '$options': 'i'}}):
    print(doc['titulo'])
for doc in libros_atlas.find({'titulo': {'$regex': '^La', '$options': 'i'}}):
    print(doc['titulo'])
    
# ==========================================
# 11. Ordenamiento, límites, saltos y contar
# ==========================================
    
# Ordenar por año descendente, limitar 5, saltar 2
for doc in libros.find().sort('anio', -1).skip(2).limit(5):
    print(doc['titulo'], doc['anio'])
for doc in libros_atlas.find().sort('anio', -1).skip(2).limit(5):
    print(doc['titulo'], doc['anio'])

# Contar documentos
count = libros.count_documents({'anio': {'$gte': 1900}})
print('Cantidad:', count)
count_atlas = libros_atlas.count_documents({'anio': {'$gte': 1900}})
print('Cantidad Atlas:', count_atlas)
