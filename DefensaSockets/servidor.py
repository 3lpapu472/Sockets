import socket
import sys
import select
from funciones import fecha_actual 
from funciones import resumen_sha256 
from funciones import limpiar 
from funciones import puerto_aleatorio 

#ANALOGIA SERVIDOR: Imaginate que el servidor es un edificio en el cual hay un pasillo largo, y en ese
#                    pasillo hay un monton de puertas que corresponden a los diversos posibles puertos de 
#                    cada socket posible que se crea de forma aleatoria al correr el servidor. Al abrir una
#                    puerta, vas a ver a un portero que dependiendo del caso(si es posible conectarse o no
#                    al socket elegido, pues te responde de una forma u otra)


RESUMEN_CLAVE = "8894592d302a89e54e495c182f4ae97907697462745daf07de41a75a63c7f718" #ResumenSha256 de la clave "honeypot2627"
i = 0 #Variable de intentos en los registros TCP

def atenderTrampas(socketEscucha, servicio, banner, respuesta):
    """Funcion con la cual dependiendo de la trampa TCP elegida por el atacante, se le 
       mostrará un mensaje falso u otro."""
    conn, addr_atacante = socketEscucha.accept()
    conn.sendall(banner.encode())
    datasos = "" #Para que la variable siempre exista de por si aunque se acabe el timeout
    try:
        conn.settimeout(2)
        datasos = conn.recv(1024).decode()
        if datasos: #Si los datos estan vacios
            conn.sendall(respuesta.encode()) #Si recibe datos, envia la respuesta acorde al banner 
    except socket.timeout as e:
        print("Salto del timeout, no hay datos :(")
    except OSError as e: #Por si acaso para no tumbar el servidor
        pass

    finally: #Para que siempre se registre independientemente de los errores
        with open("registro_ataques.txt", "a") as f: #Aqui le metemos al fichero ese todo el mensajito ese largo por cada trampa TCP en la que cae el atacante
            f.write(fecha_actual()+ ";" +str(addr_atacante[0])+ ";" +str(addr_atacante[1])+ ";" +servicio+ ";" +str(socketEscucha.getsockname()[1])+ ";" +limpiar(datasos)+"\n")        
        print("Intento de registro nº" +str(i)+ " con el socket " +info["servicio"]+ " en el puerto " +str(sock.getsockname()[1])) #Mostrasion del intento de registro del atacante
        conn.close()


s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(('127.0.0.1', 8642))
print("Administracion UDP escuchando en el puerto 8642")

trampas = {} #Estilo de hashmap de java pero en pitonaso, dada una clave(socket en este caso) se obtiene una info

for servicio, banner, respuesta in [ ("FTP", "220 ProFTPD 1.3.5 Server ready.\r\n", "530 Login incorrect.\r\n"),
                                     ("SSH", "SSH-2.0-OpenSSH_7.4\r\n", "Permission denied\r\n"),
                                     ("TELNET", "Ubuntu 16.04 LTS\r\nlogin:", "Login incorrect\r\n")]: 

    t = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    portRandom = puerto_aleatorio()
    t.bind(('127.0.0.1', portRandom))
    t.listen()
    print("Trampa " +servicio+ " escuchando en el puerto " +str(portRandom)) #Mostracion de donde esta cada Trampa
    trampas[t] = {"servicio": servicio, "banner": banner, "respuesta": respuesta}

with open("registro_ataques.txt", "w"):
    pass #Apertura del archivo sobre el que escribir el rollo de los informes del atacante


while True: 
    rlist, wlist, elist = select.select( [s] +list(trampas), [], []) # Await a read event
    for sock in rlist:
        if sock is s:
            msg, addr = s.recvfrom(1024) #Lo que pilla el socket udp del servidor
            mensajillo = msg.decode().strip()
            partes = mensajillo.split(";") #Con esto se crea un array separado cuando sale un ';'  

            if partes[0] == "estado" and len(partes) == 1:
                with open("registro_ataques.txt", "r") as f: #Lectura y conteo de las lineas del fichero
                    lineas = f.readlines()
                    msg1 = "Honeypot activo: " +str(len(lineas))+ " intentos registrados"
                    print(msg1)
                    s.sendto(msg1.encode(), (addr))
        
            elif partes[0] in ("informe","borrar") and len(partes) == 2:
                if resumen_sha256(partes[1]) != RESUMEN_CLAVE: #Caso erroneo
                    msg2 = "Clave incorrecta"
                    print(msg2)
                    s.sendto(msg2.encode(), (addr))

                elif partes[0] == "informe": #Caso de informe
                    with open("registro_ataques.txt", "r") as f:
                        lineas = f.readlines() #Aqui esta todo el contenido del fichero
                    total = len(lineas) #Numero total de intentos en el registro

                    if total == 0: #Si el registro esta vacio
                            respuestaInforme = "Registro vacio"
                    else : #Registro no vacio
                        ultimas = [linea.strip() for linea in lineas[-10:]] #Limpiado de lineas
                        while True: #Verificacion de uqe el mensaje sea menor de 1024 bytes, si lo es, lo remontamos
                            n = len(ultimas) 
                            cabecera = "Ultimos " +str(n)+ " de " +str(total)+ " intentos:"
                            respuestaInforme = cabecera + "\n" + "\n".join(ultimas) 

                            if len(respuestaInforme.encode()) <= 1024 or len(ultimas) == 1: #Verificacion de que la respuesta del informe tenga como maximo 1024 bytes
                                break
                            ultimas.pop(0)#Descartamos la ultima linea si algo falla       
                    print(respuestaInforme)
                    s.sendto(respuestaInforme.encode(), (addr))

                elif partes[0] == "borrar" : #Caso de borrar
                    msg5 = "Registro borrado"
                    print(msg5)
                    s.sendto(msg5.encode(), (addr))
                    with open("registro_ataques.txt", "w"): #Borrado del contenido del fichero ese
                        pass

            else: #Caso de accion no valida
                msg6 = "Accion no permitida"
                print(msg6)
                s.sendto(msg6.encode(), (addr))

        elif sock in trampas:
            i= i + 1 #Incremento de los intentos de registro
            info = trampas[sock]
            atenderTrampas(sock, info["servicio"], info["banner"], info["respuesta"])
            
            

s.close()
sys.exit()
