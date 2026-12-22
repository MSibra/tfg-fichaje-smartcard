"""CREAR UN OBJETO PARA ESTABLECER UNA CONEXIÓN
PODER TRABAJAR CON LAS REGISTROS DE LAS TABLAS DE UNA BASE."""

"""NOS PERMITE ACCEDER A UNA SERIE DE CLASES Y FUNCIONES PARA TRABAJAR,
CON SUS EXCEPCIONES (MÓDULO) CUANDO SE PRODUCE UN FALLO,
PARA DETERMINAR EL TIPO DE SC QUE VAMOS A INSERTAR Y
CON EL PAQUETE DE FUNCIONES DEL MÓDULO."""

"""ES LA LIBRERÍA BÁSICA DEL PROGRAMA, ALMACENADA EN UN ARCHIVO .PY DESDE
EL CUAL PODREMOS ALMACENAR LAS CLASES Y FUNCIONES QUE EJECUTAREMOS EN EL
PROGRAMA."""

"""CADA CLASE CONTIENE LAS FUNCIONES PARA
#OBTENER EL EMPLEADO,EXPORTARLO O ESCRIBIRLO.

#REGISTRAR UNA ENTR/SAL,EXPORTAR Y SABER SI ESTÁ DENTRO, 
#LO MISMO CON EL TURNO.IMPORTAMOS EL ARCHIVO 
#CONECTORES.PY PARA GESTIONAR CADA UNA DE LAS CLASES"""

#LIBRERÍAS

#region LIBRERÍAS

#EXPORTAR A FLOWCHART
from py2flowchart import pyfile2flowchart

#FECHA Y HORA
from datetime import datetime 

#IMPORTAR OBJETO MYSQL
from mysql.connector import (connection)

#PARA EXPORTAR LOS DATOS
from pandas import DataFrame

#PYSCARD: PARA TRABAJAR CON LAS SMARTCARD

#region PYSCARD
from smartcard import *;
from smartcard.Exceptions import *;
from smartcard.CardRequest import * ;
from smartcard.AbstractCardRequest import *
from smartcard import util;

#endregion

#TRABAJAR EN RED
import uuid;import socket

#OBTENCIÓN OBJETOS PARA LOS PDF

#region OBJETOS

#DETERMINAR TABLAS
import pandas as pd;

#CREAR DOCUMENTO HTML
from sqlalchemy import create_engine;

#PARA GENERAR LOS PDF
from fpdf import FPDF

#endregion

#endregion

#DATOS CONFIGURACIÓN CONEXIÓN

#region CONFIG

"""Contiene los datos del servidor a conectar (modificables),
tomando como base un servidor y un usuario por defecto para
hacer las pruebas"""

config = {"host": "HOST_LOCAL", "user": "USUARIO_LOCAL",
"password": "CLAVE_OMITIDA", "database": "BD_LOCAL"}

#endregion

"""CONEXIÓN: CLASE BASE SIN DATOS, 
LA CUAL TENDRÁ 'HERENCIAS'
DERIVADAS DE LA CLASE CONEXIÓN."""

"""INVOCADAS A TRAVÉS DE UN COMANDO DE
#MYSQL (INTRODUCIDO POR EL USUARIO), 
#CON CAPACIDAD DE DEVOLVER DATOS
#EMPLEANDO FUNCIONES INTERNAS."""

class conexion:

    """EJECUTAMOS UN COMANDO MYSQL.
    SE RECOGERÁ EL RESULTADO EN UN OBJETO"""

    #CREAR NUEVO OBJETO
    def __init__(self,comando):

        """COMENZAMOS A INICIAR UNA NUEVA CONEXIÓN CON EL ARCHIVO CONFIG,
        #SE INICIALIZA UN NUEVO CURSOR, EJECUTAMOS EL COMANDO DE LA CLASE Y
        #FINALMENTE CERRAMOS LA CONEXIÓN DEJANDO UN OBJETO"""

        #CREAR NUEVA CONEXIÓN

        self.cnx = connection.MySQLConnection(**config);

        #ACCIONES CURSOR

        #region CURSOR

        #INICIALIZAR CURSOR
        self.cur=self.cnx.cursor(buffered=True)

        #EJECUTAR COMNANDO CURSOR
        self.cur.execute(comando) 

        #OBTENER ÚLTIMO ID EN EL CURSOR
        self.uid=self.cur.lastrowid 

        self.ext = self.cur.fetchone();

        #CIERRE CURSOR
        self.cur.close();

        #endregion

        #CIERRE CONEXIÓN
        self.cnx.commit();
        self.cnx.close()

    #MÉTODOS CONEXIÓN

    #region metodos

    #EXPORTAR LIST O TUPLE DE LA CONSULTA
    def c(self): return self.ext

    #CONSULTAR ID (ÚLTIMO)
    def cv(self):
        return self.uid[0]

    #endregion

#CONECTOR

"""CLASE HEREDERA:
SE EMPLEA PARA TRABAJAR CON COMANDOS O
QUOTES QUE CONTENGAN VALORES EN SU 
ENTRADA (TUPLA O LIST)."""

class conector(conexion):

    #COMANDO + VALORES
    def __init__(self,comando,valores):

        #MISMA ESTRUCTURA...
        self.cnx = connection.MySQLConnection(**config);
        self.cur = self.cnx.cursor(buffered=True)

        #EJECUCIÓN COMANDO + VALORES ASIGNADOS
        self.cur.execute(comando,valores);

        #region final

        self.uid=self.cur.lastrowid;
        self.ext = self.cur.fetchone()

        self.cur.close();
        self.cnx.commit();
        self.cnx.close()

        #endregion

""".. EMPLEADA PARA TRABAJAR CON MATRICES O VECTORES DE DATOS
    ÚTIL PARA GESTIONAR (CONSULTAS) EN LAS TABLAS.

    SE EJECUTA SIN VALORES

    SE OBTIENEN LAS ZONAS Y
    REGISTROS DE UNA TABLA.

    PARA REALIZAR FUNCIONES ESPECÍFICAS.
    SE CREARÁ CON UN COMANDO Y
    DEVOLVERÁ DATOS SIN INTRODUCIR
    UNA TUPLA DE ENTRADA"""

class conectores(conexion):

    def __init__(self,comando):

        #region ini
        self.cmd=comando
        self.cnx = connection.MySQLConnection(**config)
        self.cur = self.cnx.cursor(buffered=True)
        #endregion

        #LERR CONSULTA Y ALMACENAR EN UN FRAME
        self.df = pd.read_sql(comando,self.cnx)

        self.cur.execute(comando);
        self.uid=self.cur.lastrowid

        #OBTENER NOMBRES DE COLUMNAS
        self.col=self.cur.column_names
        
        #ALMACENAR REGISTROS EN EL OBJETO
        self.registros=self.cur.fetchall();

        #region FIN
        self.ext = self.cur.fetchone()
        self.cur.close();
        self.cnx.commit();
        self.cnx.close()
        #endregion

    #OBTENER REGISTROS CONSULTADOS
    def regs(self): return self.registros

    #OBTENER ZONAS
    def zonas(self):

        #PREPARAR ARRAY ITEMS
        self.items=[];i=0

        #RELLENAR:
        #LAS ZONAS SE PUEDEN MODIFICAR SIN PROBLEMAS

        while i<len(self.registros):

            self.items.append(self.registros[i][1]);
            i=i+1

        return self.items

#FUNCIONES ARCHIVO CONECTORES.PY

"""EN ESTA PARTE TENEMOS LAS FUNCIONES
A EJECUTAR PARA CONSULTAR,ESCRIBIR O 
COMPLETAR UN REGISTRO A PARTIR DE UNA
CONDICIÓN CONCRETA."""

#ACCIONES Y RELLENOS DE TUPLAS

#OBTENER ATR

#ID DE LA TARJETA: BITS HISTÓRICOS
def lee(card_type):

    #REQUERIR SMARTCARD A TRAVÉS DEL SERVICE
    service = None;

    #TIPO SMARTCARD
    request = CardRequest(cardType=card_type)

    """POSTERIORMENTE ESPERAMOS POR LA TARJETA A LEER CON UN
    TRY. SI LEE LA SC, DEVUELVE SU CONTENIDO Y SI NO DA ERROR"""
    try:

        service = request.waitforcard()
    except: 

        CardRequestTimeoutException.print(
            "ERROR: No card detected")

    
    try:
        #ESTABLECER CONEXIÓN
        conn = service.connection;
        conn.connect();

        #EXPOTAR BITS HISTÓRCOS
        return util.toHexString(
            conn.getATR())

    except:

        print("NO CONNECTION")

#ESCRIBIR NOMBRE EMPLEADO
def escribe(nom):

    #INSERTAR VALORES EN EL REGISTRO
    valores=(
        idempleado(),nom)

    #CONSULTAMOS EL ID DE LA TARJETA
    conector(
        "INSERT INTO empleados (id,nombre) VALUES (%s,%s)",
        valores)

#EMPLEADO EXISTENTE O NO
def existe():

    #CONSULTAMOS LA TABLA Y OBTENEMOS LA RESPUESTA
    existe=conector(
        "SELECT EXISTS(SELECT 1 FROM empleados WHERE id = %s)",
        idempleado()).c()

    if existe:

        #SELECCIONAR Y DEVOLVER EL EMPLEADO
        con=conector(
            "SELECT * FROM empleados WHERE id= %s",
            idempleado()).c()
        
        return con

    else: 
    #DEVOLVER FALSO 
    #AL NO EXISTIR EL EMPLEADO"""
        return False
        
#SI ESTÁ O NO EN UN ORDEN        
def ordenpdte(emp,zona):
                                                                                
    a=(emp,0,zona)
    lo=conector(
        "SELECT EXISTS(SELECT 1 FROM orden WHERE idempleado = %s AND terminada= %s AND zona=%s ORDER BY idorden DESC LIMIT 1)"
    ,a).c();

    return lo

#OBTENER ORDEN CONSULTADA
def obtenorden(emp,zona,idorden):
    a=(
        emp,zona,idorden)

    lo=conector(
        "SELECT EXISTS(SELECT 1 FROM oporden WHERE idempleado = %s AND idzona= %s AND idorden=%s ORDER BY i DESC LIMIT 1)"
    ,a).c();
    return lo

#SABER SI ESTÁ O NO EN UN TURNO
def turnoencurso(iddentro,zona):

    en=(
        iddentro,zona);
    lo=conector(
        "SELECT EXISTS(SELECT 1 FROM turno WHERE iddentro = %s AND zona=%s AND horasalida IS NULL ORDER BY idturno DESC LIMIT 1)"
                ,en).c();

    return lo[0]

#SABER SI ESTÁ O NO DENTRO
def dentroencurso(emp):
    e=list();
    e.append(emp);
    lo=conector("SELECT EXISTS(SELECT 1 FROM dentro WHERE empleado = %s AND horasalida IS NULL ORDER BY id DESC LIMIT 1)"
                ,e).c()
    return lo[0]

#Nº TOTAL EMPLEADOS
def numeroempleados():
    lo=conectores(
        "SELECT COUNT(*) FROM empleados").c()
    return lo

#Nº EMPLEADOS QUE SIGUEN DENTRO
def ndentro():
    d=datetime.now().strftime(
        "%Y-%m-%d")
    lo=conector(
        "SELECT COUNT(*) FROM dentro WHERE dia = %s AND horasalida IS NULL",
        d).c();
    return lo

#.. ZONA
def numerodentrozona(zona):
    d=list();
    d.append(
        zona,
        datetime.now().strftime(
            "%Y-%m-%d"));
    lo=conector(
        "SELECT COUNT(*) FROM turno WHERE dia = %s  AND zona=%s AND horasalida IS NULL",
        d,zona).c();
    return lo

def idturno(dentro,zona):
    ls=conector(
        "SELECT idturno FROM turno WHERE iddentro = %s AND zona = %s ORDER BY idturno DESC LIMIT 1",
        (dentro,zona)).c()

    return ls

#IDDENTRO
def iddentro(empleo):
    d=datetime.now().strftime(
        "%Y-%m-%d");
    e=(d,empleo)
    ls=conector(
        "SELECT * FROM dentro WHERE dia = %s AND empleado = %s AND horasalida IS NULL ORDER BY id DESC LIMIT 1",
        e).c();
    return ls[0]

#IDEMPLEADO
def idempleado():
    card_type = AnyCardType();
    e=list();
    e.append(lee(
        card_type));
    return e

#"""PARA COMPLETAR CADA UNO DE LOS TURNOS"""
def rellturno(idturno,zona):

    #RELLENAR
    e=(idturno,zona);
    lo=conector("SELECT * FROM turno WHERE iddentro = %s AND zona= %s ORDER BY idturno DESC LIMIT 1",
                e).c();
    return lo

#RELLENAR VECTOR
def relldentro(emp):

    lo=conector(
        "SELECT * FROM dentro WHERE empleado = %s AND dia=%s ORDER BY id DESC LIMIT 1",
        (emp,datetime.now().strftime(
            "%Y-%m-%d"))).c();
    return lo

#RELLENAR ORDEN
def rellorden(empl):
    empl;
    lo=conector(
        "SELECT * FROM orden WHERE idempleado = %s ORDER BY id DESC LIMIT 1"
        ,empl).c();
    return lo

#RELLENAR OPERACIÓN ORDEN
def relloporden(emp,zona,idorden):
    lo=conector(
        "SELECT * FROM oporden WHERE idorden = %s AND idempleado=%s AND idzona=%s ORDER BY id DESC LIMIT 1",
    (idorden,emp,datetime.now().strftime(
        "%Y-%m-%d"),zona)).c()
    return lo

"""ESTAS FUNCIONES LAS EMPLEAREMOS
PARA PODER UBICAR CADA LECTOR"""

#COMPROBAR SI EL DISPOSITIVO ESTÁ EN LA ZONA
def comprobar(zona):
    ip=ipdisp()
    l=conectores(
        "SELECT EXISTS(SELECT 1 FROM zonas WHERE idzona = %s)"
        ,(zona)).c()

    if l[2]==ipdisp() and l[1]==mac():
        return True
    else:
        return False

def mac():#OBTENER DIRECCIÓN MAC DISPOSITIVO
    dirmac = ':'.join(['{:02x}'.format((uuid.getnode() >> elements) & 0xff) for elements in range(0,2*6,2)][::-1])
    return dirmac
def ipdisp():#OBTENER LA IP DEL DISPOSITIVO
    hostname = socket.gethostname();ip_address = socket.gethostbyname(hostname)
    direccion_ip = ip_address;return direccion_ip
#a=pyfile2flowchart('conectores.py', 'export.html')

