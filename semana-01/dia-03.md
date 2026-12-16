Aqui Vi mi "primer" vistazo de SQL ya que haces dos años no tocaba nada relacionado a SQL lo que vi fue:
SELECT: sirve para mostrar cualquier tabla pero debe funcionar con un FROM
FROM: sirve para traer o seleccionar la tabla, en este caso hice un ejercicio con la tabla clientes, asi que SELECT y FROM trabajan en conjunto
WHERE: Se podria decir que es como un filtro o como una condicional, sirver para filtrar algun tipo de dato en especifico, en este caso lo utilice para filtrar por ciudad, por ciudad y por edad
ORDER BY: Sirve para ordenar el resultado de la consulta de menor a mayor y si se le agrega DESC al final se ordena de mayor a menor

SELECT * FROM clientes;
SELECT nombre, ciudad FROM clientes;
SELECT * FROM clientes WHERE ciudad = 'Pereira';
SELECT * FROM clientes WHERE edad > 30;
SELECT * FROM  clientes ORDER BY edad;
SELECT nombre, edad FROM clientes;
SELECT * FROM clientes WHERE ciudad = 'Manizales';
SELECT * FROM clientes ORDER BY edad DESC;