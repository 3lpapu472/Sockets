Este fichero denominado "DefensaSockets" va a acerca de una practica bastante chula que me pusieron en una asignatura de Redes que curse durante 
mi grado de teleco, el caso es que la idea basica es la creacion de un honeypot para registrar los diversos ataques posibles de otros usuarios ajenos
a la red propia del servidor. El servidor posee 4 sockets, de los cuales uno es de tipo UDP(que realiza la accion de administrar) y 3 sockets TCP que 
hacen de trampa para ir pillando los datos de los posibles atacantes cuando interactuan con estos ultimos.

El cliente se conecta con el servidor especificando en la linea de argumentos a la hora de ejecutar los parametros dados, tales como la accion a realizar, 
la ip a la que conectarse, la clave, o el puerto especifico al cual conectarse entre otras diversas opciones.

Como tal el cliente no necesita seleccionar el tipo de socket a emplear con un "select" ni nada similar, solamente dependiendo de los argumentos dados selecciona 
si emplear el socket udp o el tcp

El socket UDP cubre acciones como "borrar", "informe" y "estado"; de las cuales, para ejecutarlo correctamente cualquiera de estas 3 opciones, hay que proporcionar
correctamente los argumentos en linea de comandos. Las acciones de "borrar" e "informe" necesitan la clave 'honeypot2627' para funcionar correctamente
Ejemplo para "borrar": >> python3 cliente.py borrar 127.0.0.1 honeypot2627
Ejemplo para "estado": >> python3 cliente.py estado 127.0.0.1

El socket TCP cubre acciones como "escanear" con la cual hace un escaneo de puertos a traves de una funcion proporcionada en el fichero "funciones.py" para ello
de unos 2000 puertos como maximo, y por otro lado, cubre tambien otra funcion llamada "conectar" con la cual se conecta directamente con un puerto especifico, si
hubo exito recibira un banner acorde al socket al que se conecto, sino le enviara un mensaje de "Conexion Rechazada"
Ejemplo para "escanear": >> pyhton3 escanear 127.0.0.1 20000 21578
Ejemplo para "conectar": >> python3 conectar 127.0.0.1 20786 hola

DE TODOS MODOS DEJARE UNA CAPTURA DE PANTALLA DE EJEMPLO DE USO POR SI ACASO :D
