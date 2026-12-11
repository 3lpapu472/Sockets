import socket
import sys

#ANALOGIA CLIENTE: el cliente es solamente un visitante que viene a hacer una cosa cada vez que se 
#                  se ejecuta(ya sea preguntar en administracion, recorrer el pasillo o llamar a una
#                  puerta) y luego se pira. No hara falta que atienda a varias cosas a la vez, por lo
#                  que no necesitara del uso de select ni fockin bucles infinitos


accion=str(sys.argv[1]) 
host = sys.argv[2]

if accion == "estado": #Necesita 2 argumentos en total
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.sendto(accion.encode(), (host, 8642)) #Envio al server los datos de la terminal
    try:
        s.settimeout(3) #Timeout de 3 segundos
        datasos = s.recv(1024).decode()
        print(datasos)
    except socket.timeout as e:
        print("El servidor no responde") 


elif accion in ("informe", "borrar"): #Necesita 3 arguentos en total
    clave = sys.argv[3]
    datosServer = accion + ';' +clave
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.sendto(datosServer.encode(), (host, 8642)) #Envio al servidor de los datos de la terminal
    try:
        s.settimeout(3) #Timeout de 3 segundos esperando una respuesta del servidor
        datasos = s.recv(1024).decode()
        print(datasos)
    except socket.timeout as e:
        print("El servidor no responde")


elif accion == "escanear": 
    port1 = int(sys.argv[3])
    port2 = int(sys.argv[4])
    i = 0 #Nº de puertos abiertos
    if port1 < port2 and (port2 +1 - port1) <= 2000: #Verificacion de que haya como maximo 2000 puertos a escanear
    
        for puerto in range(port1 , port2 + 1): #Bucle for para recorrer todos los puertos dados
            s1 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s1.settimeout(0.5) #Timeout de 0.5 segundos
            resultado = s1.connect_ex((host, puerto)) #La funcion connect_ex() devuelve un 0 si el puerto esta abierto
            
            if resultado == 0:
                try:
                    infoBanner = s1.recv(1024).decode().strip()
                    if infoBanner == "Ubuntu 16.04 LTS\r\nlogin:": #Modificacion del banner del TELNET
                        infoBanner = "Ubuntu 16.04 LTS | login:"
                    i +=1 #Incremento de puertos abiertos
                    print("Puerto " +str(puerto)+ " abierto: " +str(infoBanner))
                    s1.close() #Lo cierro al terminar con tal puerto
                except socket.error as e:
                    print("Nada recibido del server aun...")
                    i += 1
        print("Escaneo finalizado: " +str(i)+ " puertos abiertos de " +str(port2 + 1 - port1)+ " analizados")


elif accion == "conectar":
    port = int(sys.argv[3]) #Puerto concreto al que conectarnos
    cosa = sys.argv[4]
    s1 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s1.connect((host, port)) 
    except socket.error as e:
            print("Conexion rechazada")
            sys.exit()
    try:
        infoBanner = s1.recv(1024).decode().strip()
        print(infoBanner) #Esto muestra el banner del socket TCP escogido
        s1.sendall(cosa.encode()) 
        infoRes  = s1.recv(1024).decode().strip()
        print(infoRes) #Esto imprime en el lado del cliente la respuesta falsa del servidor
    except OSError as e: #Para evitar sorpresas graciosas
        print("") #No mostrare nada ya que el enunciado no dice nada acerca de este fockin caso
        

else:
    print("Accion no soportada aun a dia de hoy, prueba otra vez anda") 
    sys.exit()
    
