import os
import django
from django.conf import settings

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'biblioteca_project.settings')
django.setup()

from libros.models import Autor, Categoria, Editorial, Libro, Prestamo

# Crear autores de ejemplo
autores = [
    {'nombre': 'Gabriel García Márquez', 'fecha_nacimiento': '1927-03-06', 'pais_origen': 'Colombia', 'biografia': 'Escritor colombiano, premio Nobel de Literatura.'},
    {'nombre': 'Isabel Allende', 'fecha_nacimiento': '1942-08-02', 'pais_origen': 'Chile', 'biografia': 'Escritora chilena, autora de La casa de los espíritus.'},
    {'nombre': 'Mario Vargas Llosa', 'fecha_nacimiento': '1936-03-28', 'pais_origen': 'Perú', 'biografia': 'Escritor peruano, premio Nobel de Literatura.'},
    {'nombre': 'Julio Cortázar', 'fecha_nacimiento': '1914-08-26', 'pais_origen': 'Argentina', 'biografia': 'Escritor argentino, autor de Rayuela.'},
    {'nombre': 'Carlos Fuentes', 'fecha_nacimiento': '1928-11-11', 'pais_origen': 'México', 'biografia': 'Escritor mexicano, autor de La región más transparente.'},
    {'nombre': 'Pablo Neruda', 'fecha_nacimiento': '1904-07-12', 'pais_origen': 'Chile', 'biografia': 'Poeta chileno, premio Nobel de Literatura.'},
]

for autor_data in autores:
    Autor.objects.get_or_create(**autor_data)

# Crear categorías
categorias = [
    {'nombre': 'Ficción', 'descripcion': 'Obras de ficción literaria.', 'activa': True},
    {'nombre': 'No Ficción', 'descripcion': 'Obras basadas en hechos reales.', 'activa': True},
    {'nombre': 'Ciencia Ficción', 'descripcion': 'Género que explora temas científicos y tecnológicos.', 'activa': True},
    {'nombre': 'Poesía', 'descripcion': 'Colecciones de poemas y versos.', 'activa': True},
    {'nombre': 'Biografía', 'descripcion': 'Vidas de personas notables.', 'activa': True},
]

for cat_data in categorias:
    Categoria.objects.get_or_create(**cat_data)

# Crear editoriales
editoriales = [
    {'nombre': 'Editorial Sudamericana', 'pais': 'Argentina', 'email': 'info@sudamericana.com'},
    {'nombre': 'Penguin Random House', 'pais': 'Estados Unidos', 'email': 'contact@penguinrandomhouse.com'},
    {'nombre': 'Alfaguara', 'pais': 'España', 'email': 'info@alfaguara.com'},
    {'nombre': 'Fondo de Cultura Económica', 'pais': 'México', 'email': 'info@fce.com.mx'},
    {'nombre': 'Seix Barral', 'pais': 'España', 'email': 'info@seixbarral.com'},
]

for ed_data in editoriales:
    Editorial.objects.get_or_create(**ed_data)

# Crear libros
libros = [
    {
        'isbn': '9780307474728',
        'titulo': 'Cien años de soledad',
        'autor': Autor.objects.get(nombre='Gabriel García Márquez'),
        'editorial': Editorial.objects.get(nombre='Editorial Sudamericana'),
        'fecha_publicacion': '1967-05-30',
        'numero_paginas': 417,
        'sinopsis': 'La saga de la familia Buendía en Macondo.',
        'precio': 25.99,
        'stock': 10,
        'estado': 'disponible',
        'calificacion': 4.8,
    },
    {
        'isbn': '9780060883287',
        'titulo': 'La casa de los espíritus',
        'autor': Autor.objects.get(nombre='Isabel Allende'),
        'editorial': Editorial.objects.get(nombre='Penguin Random House'),
        'fecha_publicacion': '1982-01-01',
        'numero_paginas': 368,
        'sinopsis': 'Historia de la familia Trueba en Chile.',
        'precio': 19.99,
        'stock': 8,
        'estado': 'disponible',
        'calificacion': 4.5,
    },
    {
        'isbn': '9788466334010',
        'titulo': 'La ciudad y los perros',
        'autor': Autor.objects.get(nombre='Mario Vargas Llosa'),
        'editorial': Editorial.objects.get(nombre='Alfaguara'),
        'fecha_publicacion': '1963-01-01',
        'numero_paginas': 432,
        'sinopsis': 'Novela sobre la vida en un colegio militar.',
        'precio': 22.50,
        'stock': 5,
        'estado': 'disponible',
        'calificacion': 4.2,
    },
    {
        'isbn': '9788432216060',
        'titulo': 'Rayuela',
        'autor': Autor.objects.get(nombre='Julio Cortázar'),
        'editorial': Editorial.objects.get(nombre='Editorial Sudamericana'),
        'fecha_publicacion': '1963-01-01',
        'numero_paginas': 736,
        'sinopsis': 'Novela experimental sobre la vida de Horacio Oliveira.',
        'precio': 28.99,
        'stock': 7,
        'estado': 'disponible',
        'calificacion': 4.6,
    },
    {
        'isbn': '9789681603010',
        'titulo': 'La región más transparente',
        'autor': Autor.objects.get(nombre='Carlos Fuentes'),
        'editorial': Editorial.objects.get(nombre='Fondo de Cultura Económica'),
        'fecha_publicacion': '1958-01-01',
        'numero_paginas': 320,
        'sinopsis': 'Retrato de la Ciudad de México en los años 40.',
        'precio': 24.50,
        'stock': 6,
        'estado': 'disponible',
        'calificacion': 4.3,
    },
    {
        'isbn': '9788423342240',
        'titulo': 'Veinte poemas de amor y una canción desesperada',
        'autor': Autor.objects.get(nombre='Pablo Neruda'),
        'editorial': Editorial.objects.get(nombre='Seix Barral'),
        'fecha_publicacion': '1924-01-01',
        'numero_paginas': 80,
        'sinopsis': 'Colección de poemas de amor.',
        'precio': 15.99,
        'stock': 12,
        'estado': 'disponible',
        'calificacion': 4.7,
    },
    {
        'isbn': '9780307476463',
        'titulo': 'El amor en los tiempos del cólera',
        'autor': Autor.objects.get(nombre='Gabriel García Márquez'),
        'editorial': Editorial.objects.get(nombre='Editorial Sudamericana'),
        'fecha_publicacion': '1985-01-01',
        'numero_paginas': 368,
        'sinopsis': 'Historia de amor entre Fermina Daza y Florentino Ariza.',
        'precio': 23.99,
        'stock': 9,
        'estado': 'disponible',
        'calificacion': 4.4,
    },
    {
        'isbn': '9780060933166',
        'titulo': 'Paula',
        'autor': Autor.objects.get(nombre='Isabel Allende'),
        'editorial': Editorial.objects.get(nombre='Penguin Random House'),
        'fecha_publicacion': '1994-01-01',
        'numero_paginas': 352,
        'sinopsis': 'Memorias de la autora durante la enfermedad de su hija.',
        'precio': 21.50,
        'stock': 4,
        'estado': 'disponible',
        'calificacion': 4.1,
    },
]

for libro_data in libros:
    libro, created = Libro.objects.get_or_create(isbn=libro_data['isbn'], defaults=libro_data)
    if created:
        # Agregar categorías
        if 'Cien años' in libro.titulo or 'La casa' in libro.titulo or 'La ciudad' in libro.titulo or 'Rayuela' in libro.titulo or 'La región' in libro.titulo or 'El amor' in libro.titulo:
            libro.categorias.add(Categoria.objects.get(nombre='Ficción'))
        elif 'Veinte poemas' in libro.titulo:
            libro.categorias.add(Categoria.objects.get(nombre='Poesía'))
        elif 'Paula' in libro.titulo:
            libro.categorias.add(Categoria.objects.get(nombre='Biografía'))
        else:
            libro.categorias.add(Categoria.objects.get(nombre='Ficción'))

# Crear préstamos
prestamos = [
    {
        'libro': Libro.objects.get(titulo='Cien años de soledad'),
        'nombre_usuario': 'Juan Pérez',
        'email_usuario': 'juan@example.com',
        'fecha_devolucion_esperada': '2026-04-15',
        'estado': 'activo',
    },
    {
        'libro': Libro.objects.get(titulo='La casa de los espíritus'),
        'nombre_usuario': 'María García',
        'email_usuario': 'maria@example.com',
        'fecha_devolucion_esperada': '2026-04-10',
        'estado': 'activo',
    },
    {
        'libro': Libro.objects.get(titulo='Rayuela'),
        'nombre_usuario': 'Carlos López',
        'email_usuario': 'carlos@example.com',
        'fecha_devolucion_esperada': '2026-04-05',
        'estado': 'devuelto',
    },
    {
        'libro': Libro.objects.get(titulo='Veinte poemas de amor y una canción desesperada'),
        'nombre_usuario': 'Ana Rodríguez',
        'email_usuario': 'ana@example.com',
        'fecha_devolucion_esperada': '2026-04-20',
        'estado': 'activo',
    },
    {
        'libro': Libro.objects.get(titulo='El amor en los tiempos del cólera'),
        'nombre_usuario': 'Pedro Martínez',
        'email_usuario': 'pedro@example.com',
        'fecha_devolucion_esperada': '2026-03-30',
        'estado': 'retrasado',
    },
    {
        'libro': Libro.objects.get(titulo='Paula'),
        'nombre_usuario': 'Laura Sánchez',
        'email_usuario': 'laura@example.com',
        'fecha_devolucion_esperada': '2026-04-12',
        'estado': 'activo',
    },
]

for prestamo_data in prestamos:
    Prestamo.objects.get_or_create(
        libro=prestamo_data['libro'],
        nombre_usuario=prestamo_data['nombre_usuario'],
        defaults=prestamo_data
    )

print("Datos de ejemplo creados exitosamente.")