from conectores import *

"""CREAMOS UN OBJETO PARA OBTENER EL EMPLEADO CON TODOS SUS DATOS,
SACAMOS UNA LIST CON TODOS LOS VALORES DEL REGISTRO A TRAVÉS DE LA FUNCIÓN .P().
SE COMPRUEBA SI EXISTE Y, EN EL CASO DE EXISTIR SE 'RELLENA'
EL REGISTRO ÍNTEGRO. ES LO PRIMERO QUE SE HACE AL INTRODUCIR 
UNA TARJETA EN EL LECTOR"""

class empleado:

    """PARA CREAR EL OBJETO CONSULTAMOS DE ANTEMANO
    SI EXISTE ESE EMPLEADO OBTENIENDO UNA RESPUESTA"""

    #DEVUELVE T/F
    def __init__(self):self.e=existe()

    """TENEMOS 2 FUNCIONES PARA CONSULTAR EL Nº DE EMPLEADOS
    Y LA OBTENCIÓN DE UN EMPLEADO"""

    #OBTENER EL EMPLEADO (FICHA)
    def p(self):

        """CREAMOS UN LIST VACÍO PARA IR ALMACENANDO CADA
        #UNO DE LOS APARTADOS QUE CONTIENE EL REGISTRO A CONSULTAR
        #EN ESTE CASO CONSULTAMOS SU ID Y SU FICHA (NOMBRE)"""

        e=list();
        e.append(self.e[0]);
        e.append(self.e[1])

        return e

"""UN EMPLEADO PUEDE ENTRAR Y SALIR VARIAS VECES
DE LA MISMA FÁBRICA EN UN MISMO DÍA. 

CONTIENE LAS FUNCIONES PARA LEER
EL REGISTRO,METERLO O SACARLO 
(CERRAR EN/SAL) EN LA PUERTA QUE SEPARA
EL RECINTO DE LA FÁBRICA DEL EXTERIOR"""

class fabrica:

    

    #MAIN
    def __init__(self,empleado):

        """PARA INICIAR EL OBJETO, 
        NECESITAMOS UN ID DEL EMPLEADO,
        PODEMOS GESTIONAR SU ENTRADA O SU
        SALIDA."""

        """ALMACENAMOS LOCALMENTE ESE IDEMPLEADO
        Y COMPROBAREMOS SI SE ENCUENTRA DENTRO."""

        
        self.empl=empleado

    """EN FUNCIÓN DE SU SITUACIÓN
    PUEDE ENTRAR O SALIR."""

    #region METESACA

    def meter(self):

        #INTRODUCIR UNA ENTRADA->CREAR NUEVO IDDENTRO

        """SE CREA UNA NUEVA JORNADA DENTRO DE UN DÍA
        #DE UN EMPLEADO, DESDE QUE ENTRA HASTA QUE SALE
        #DE LA MISMA.""" 

        
        e=(datetime.now().strftime(
            "%Y-%m-%d"),
           self.empl)
        """EN UN MISMO DÍA PUEDE HABER VARIAS ENTRADAS
        #Y SALIDAS. OBTENERMOS EL DÍA Y EL EMPLEADO Y REGISTRAMOS 
        #UN NUEVO IDDENTRO"""

        conector(
            "INSERT INTO dentro (dia,empleado) VALUES (%s,%s)",
            e)

        """RELLENAMOS EL BOOL PARA INDICAR QUE
        #EL EMPLEADO SE ENCUENTRA DENTRO DEL TURNO."""

        self.inout=True

    def sacar(self):
        
        #SACAR (INTR. SALIDA)->CERRAR IDDENTRO

        """RECURRIMOS A OTRA FUNCIÓN DE CONECTORES, YA QUE AL SACAR A UN
        #EMPLEADO DE UNA JORNADA SE SUPONE QUE YA HAY UN IDDENTRO EN CURSO.
        #CON EL RELLENAR LO QUE HACEMOS ES CONSULTAR LOS DATOS DEL TURNO EN CURSO
        #PARA PODER TRABAJAR CON ÉL. POSTERIORMENTE REGISTRAMOS SU SALIDA Y ACTUALIZAMOS
        #EL REGISTRO EN LA BASE."""

        self.dentro=relldentro(self.empl)
        self.inout=False

        conector("UPDATE dentro SET horasalida=%s WHERE id = %s AND horasalida IS NULL",
                 (datetime.now().strftime(
                     "%H:%M:%S"),
                  self.dentro[0]))

        #endregion

    #FUNCIONES DE CONSULTA DEL OBJETO CREADO

    #OBTENER REGISTRO DENTRO
    def p(self):

        self.dentro=relldentro(self.empl)
        return self.dentro

    #ESTÁ O NO DENTRO? T/F
    def io(self):return self.inout

    #ACCIÓN LECTURA
    def act(self):

        #ENTRA O SALE DEPENDIENDO
        # DE SI ESTÁ DENTRO O NO

        if dentroencurso(self.empl):

            #CERRAR JORNADA
            self.sacar()

        else:
            #NUEVA JORNADA
            self.meter()

"""GESTIONAR UN NUEVO TURNO
#CONOCIENDO EL IDEMP,IDDENTRO 
#Y LA ZONA. SE METE SACA Y SE
#OBTIENE UN REGISTRO"""

class turno:

    """PARA CREAR EL NUEVO OBJETO QUE ALMACENE EL
    TURNO, DEBE EXISTIR EL EMPLEADO, ESTAR EN UNA ZONA
    CONCRETA Y TENER UNA ENTRADA REGISTRADA"""
    def __init__(self,empleado,zona,iddentro):

        #ALMACENAR EN EL OBJETO

        #EMPLEADO
        self.emp=empleado;

        #JORNADA DENTRO
        self.dentro=iddentro;

        #ZONA TURNO
        self.zona=zona

    #TURNO

    #region TURNO

    #NUEVO TURNO A REGISTRAR (ENTRA)
    def meter(self):
        e=(self.dentro,
           self.zona,self.emp)

        conector("INSERT INTO turno"
                 "(iddentro,zona,"
                 "idempleado)"
                 " VALUES"
                 "(%s,%s)",
                 e)
        self.turno=rellturno(
            self.dentro,
            self.zona);

        self.inout=True

    #CERRAR TURNO (SALE)
    def sacar(self):

        #OBTENER EL TURNO EN CURSO
        self.turno=rellturno(
            self.dentro,
            self.zona)

        #CERRAR EL TURNO
        conector("UPDATE"/
                "turno SET horasalida=%s"/
                "WHERE idturno = %s"/
                "AND idempleado= %s"/ 
                "AND horasalida IS NULL",
                (datetime.now().strftime("%H:%M:%S"),
                 self.turno[0],
                 self.emp))

        #ACTUALIZAR
        self.turno=rellturno(
            self.dentro,
            self.zona);
        #FUERA
        self.inout=False

    #EXPORTAR TURNO
    def p(self): return self.turno
    
    #EN TURNO?
    def io(self): return self.inout
    
    #ACCIÓN
    def act(self):

        """SI SE ENCUENTRA DENTRO DE UN TURNO 
        SE ENTIENDE QUE EL EMPLEADO SALDRÁ DE 
        LA ZONA Y DEL TURNO."""
        if turnoencurso(iddentro,self.zona):

            self.sacar()
        else:
            #METER CREANDO UN NUEVO TURNO DENTRO
            self.meter()


    #endregion

"""GESTIONAR ORDEN FABRICACIÓN EXTERNA
#ENVIADA DESDE FUERA DE LA FÁBRICA O DE
#LAS ZONAS DE TRABAJO"""

class operar:

    """SE OBTIENEN LOS DATOS DE LA ORDEN MÁS RECIENTE QUE
    #EL EMPLEADO TENGA ASIGNADA EN ESA ZONA DE TRABAJO.

    #EL REGISTRO DE LA MISMA SE PUEDE HACER EN UN LECTOR
    #QUE ESTÉ SITUADO DENTRO DE LA ZONA DE TRABAJO"""

    #GESTIONAR ORDEN
    def __init__(self,empleado
                 ,zona,iddentro,idturno):

        """PARA GESTIONAR UNA ORDEN NECESITAMOS SABER
        SI DEBEMOS INICIAR O FINALIZAR UNA ORDEN EXISTENTE"""

        self.emp=empleado;
        self.dentro=iddentro
        self.zona=zona;
        self.turn=idturno

        """COMPROBAR SI HAY UNA ORDEN
       PENDIENTE EN ESA ZONA"""

        self.ord=ordenpdte(
            self.emp,zona)

    #INICIAR ORDEN
    def inicia(self):

        #CREAMOS LA OPERACIÓN A REALIZAR
        e=(datetime.now().strftime(
            "%H:%M:%S"),
           self.ord[1],
           self.empl,
           self.zona)

        conector(
          "INSERT INTO oporden"
          "(inicio,idorden,idempleado,idzona)"
          "VALUES (%s,%s,%s,%s)",
            e)

        self.orden=rellorden(self.emp,
                             self.zona,
                             self.ord[0])
    #FINALIZAR ORDEN
    def fin(self):

        conector(
            "UPDATE oporden SET fin=%s WHERE idorden = %s AND idempleado= %s AND horasalida IS NULL",
            (datetime.now().strftime("%H:%M:%S"),
             self.ord[1],self.empl))
    
    #EXPORTAR LISTA CON LOS DATOS DE LA ORDEN
    def p(self):return self.orden

    #ACCIÓN
    def act(self):
        #SI NO TERMINADA LA ÚLTIMA...
        if not self.ord[4]:

            self.fin()

        #EJECUTA LA ORDEN
        else: self.inicia()