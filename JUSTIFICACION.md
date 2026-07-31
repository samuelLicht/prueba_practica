## Justificacion tecnica:

Elegi python con SQLite ya que a la hora de elaborar la prueba el SQLite viene directamente en las librerias estandar del python asi que no depende de alguna instalacion externa ni configurar ningun motor de base de datos y una interfaz de consola 

## organizacion de carpetas

separe el proyecto en:
 models/ (aca esta el acceso a datos asi como es la conexcion, creacion de tabla y las operaciones CRUD)
 controllers/ (Reglas donde implemente validaciones estandar para nombre precio y stock a la hora de crear un articulo )
 main.py Aca va directamente todo lo que es la logica y diseño " todo esta directamente en el terminal" junto con las funcionalidades de crear, editar, leer y eliminar

## Retos al momento de elaborarlo

Llegaron errores en la base de datos a la hora de colocar que traeria la entidad producto y llegaron otros al hacer las validaciones en el producto controller
