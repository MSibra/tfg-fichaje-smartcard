#"""Ventana principal o interfaz con la que se va a trabajar.
#Puede estar dentro de la Raspberry o de un ordenador con acceso a escritorio remoto
#Para esta parte importaremos las librerías de Tkinter a la vez que importaremos
#los .py con las ventanas adicionales."""
from tkinter import *;import tkinter as tk;import tkinter.ttk as ttk;import tk_tools
#"""Archivo con las clases 
#(cada clase tiene una tabla)"""
from fabrica import *
#"""Ventana adicional con
#el contenido de cada tabla de
#la base. Para poder instanciarla"""
from registroempleados import *
#"""Para iniciar el programa se crea una objeto llamado vnt,
#la primera ventana a ejecutar automáticamente con sus
#objetos""" 
class vnt:#main
    #"""Ejecuta un main al llamar a la clase.
    #A través de las funciones se pueden modificar
    #el funcionamiento de los componentes a la hora
    #de actualizarse. Por defecto se hace con un botón
    #pero puede configrse para que lo haga cada x ms"""
    def __init__(self):#main
        #"""Crear ventana"""
        self.win = tk.Tk();self.win.title("Control programa")
        #""""Definimos las variables globales,las
        #clases y la configuración"""
        self.var();self.dirdispositivo()
        self.cls();self.config()
        #"""El loop es para mantener abierta
        #la ventana"""
        self.win.mainloop()
    #"""Clases a invocar en la ventana, una de las
    #ventajas es la posibilidad de adaptar el programa
    #dependiendo de la ubicación del lector"""
    def cls(self):#declarar cada uno de los objetos de la ventana
        global add,bot,mon,zon,orde
        mon=monitor(self.win)
        bot=botonera(self.win)
        zon=zonas(self.win)
        add=adder(self.win)
        orde=orden(self.win)
    #"""Variables globales 
    #y configuración"""
    def config(self):#propiedades ventana
        #"""Definimos la configuración de la ventana, con
        #su tamaño y su ubicación en la matriz"""
        self.win.rowconfigure(0, minsize=100, weight=1)
        self.win.columnconfigure(1, minsize=100)
    def var(self):#inicializar variables
        #"""Variables globales
        #accesibles, son las que van a
        #actualizarse automáticamente en
        #las entries asignadas"""
        global idem,fcha,idor,hen,hsal,iden,zon,fcha2,check,idt,dia,zona,nz,ndentr,dmac,dip
        #Direcciones
        dip=tk.StringVar()
        dmac=tk.StringVar()
        ndentr=tk.IntVar()
        idem=tk.StringVar()
        fcha=tk.StringVar()
        iden=tk.StringVar()
        zona=IntVar()
        fcha2=StringVar()
        check=tk.IntVar(value=0)
        hen=tk.StringVar()
        hsal=tk.StringVar()
        idt=tk.StringVar()
        dia=tk.StringVar()
        idor=tk.StringVar()
        nz=IntVar()
    def dirdispositivo(self):#ubicar dispositivo
        dip.set(ipdisp())
        dmac.set(mac())
class orden:#datos orden de trabajo
        #"""Cada win indica la llamada a la ventana
        #principal. Contiene sus labels entries con
        #su propio frame"""
        def __init__(self,win):#main
            #"""Definimos el frame integrado,labels,entries
            #y los 2 botones asociados a comandos (funciones)"""
            self.frm_or = tk.Frame(win,relief=tk.FLAT,bd=1)
            self.frms();self.lbls();self.entries();self.btns()
        def frms(self):#forms
            self.frm_or1 = tk.Frame(self.frm_or,relief=tk.FLAT,bd=1)
            self.frm_or.grid(row=1, column=1, sticky="w")
            self.frm_or1.grid(row=1, column=0, sticky="w")
        def lbls(self):#etiquetas
            tk.Label(self.frm_or1, text="OP").grid(column=0, row=0)
            tk.Label(self.frm_or1, text="Inicio").grid(column=0, row=1)
            tk.Label(self.frm_or1, text="Fin").grid(column=0, row=2)
        def btns(self):#botones
            #"""Comprobar y registrar acción sobre
            #la orden. Botón para 'finalizar' la orden dada
            #y para comprobar si hay más órdenes"""
            self.lee = tk.Button(self.frm_or1,text="Check")
            self.lee.grid(row=3,column=0,sticky="w")
            self.lee2 = tk.Button(self.frm_or1,text="Orden");self.lee2.grid(row=3,column=1,sticky="w",padx=5)
        def entries(self):#entries
            idordenn_en = ttk.Entry(self.frm_or1, width=20, textvariable=idor,state=tk.DISABLED);idordenn_en.grid(column=1, row=0)
            idi_i_en=ttk.Entry(self.frm_or1, width=20, textvariable=hen,state=tk.DISABLED);idi_i_en.grid(column=1, row=1)
            id_f_en=ttk.Entry(self.frm_or1, width=20, textvariable=hsal,state=tk.DISABLED);id_f_en.grid(column=1, row=2)
        def meteop(self,op):#Registrar operacion
            #Rellenar entries
            self.idor.set(op[0]);self.hen.set(op[3]);self.hsal.set(op[4]) 
        def checkop(self,op):#boton check
            op.act()
class adder:#agrega empleado(1,1)
        #"""Programado para que
        #esté inicialmente deshabilitado y,
        #una vez recibido el token de la no
        #existencia de un empleado-> habilitar"""
        def __init__(self,win):
            self.frm_ad = tk.Frame(win, relief=tk.FLAT,bd=1);self.frm_ad.grid(row=1, column=1, sticky="w")
            self.frm_ad1 = tk.Frame(self.frm_ad, relief=tk.FLAT,bd=1);self.frm_ad1.grid(row=0, column=0, sticky="ns")
            self.lbls();self.entries();self.btns()
        def lbls(self):#etiquetas
            tk.Label(self.frm_ad1, text="Ficha").grid(column=0, row=0);tk.Label(self.frm_ad1, text="IDEmpleado").grid(column=0, row=1)
            tk.Label(self.frm_ad1, text="EXISTE?").grid(column=0, row=2)
        def entries(self):#entradas
            idem_en = ttk.Entry(self.frm_ad1, width=15, textvariable=idem,state=tk.DISABLED);idem_en.grid(column=1, row=1)
            ficha_en = ttk.Entry(self.frm_ad1, width=15, textvariable=fcha2,state=tk.DISABLED);ficha_en.grid(column=1, row=0)
        def btns(self):#botones
            self.adh = tk.Button(self.frm_ad1, text="Añadir Empleado",command=adh,state=tk.DISABLED)
            self.adh.grid(row=3, column=1, sticky="w")#...expandir vert.
        def noempl(self):#habilitar
            self.bot.col(0);self.adh['state']=tk.ACTIVE;self.ficha_en['state']=tk.NORMAL
        def siempl(self):#deshabilitar
            self.bot.col(0);self.adh['state']=tk.DISABLED;self.ficha_en['state']=tk.DISABLED
class monitor:#monitor con los datos del empleado,dentro,turno y orden (0,1)
        def __init__(self,vnt):
            self.frm_mn = tk.Frame(vnt, relief=tk.FLAT,bd=1)
            self.frms();self.lbls();self.entries()
        def frms(self):
            self.frm_mn.grid(row=0, column=1, sticky="n")
            self.frm_mn1 = tk.Frame(self.frm_mn, relief=tk.FLAT,bd=1)
            self.frm_mn2 = tk.Frame(self.frm_mn, relief=tk.FLAT,bd=1)
            self.frm_mn3 = tk.Frame(self.frm_mn, relief=tk.FLAT,bd=1)
            self.frm_mn4 = tk.Frame(self.frm_mn, relief=tk.FLAT,bd=1)
            self.frm_mn1.grid(row=0, column=1, sticky="ns")
            self.frm_mn2.grid(row=0, column=3, sticky="ns")
            self.frm_mn3.grid(row=0, column=2, sticky="ns")
            self.frm_mn4.grid(row=0, column=4, sticky="ns")
        def lbls(self):
        #Columna 0:ficha,empleado,dentro,turno,orden
            tk.Label(self.frm_mn1, text="Ficha").grid(column=0, row=0);tk.Label(self.frm_mn1, text="IDEmpleado").grid(column=0, row=1)
            tk.Label(self.frm_mn1, text="IDDentro").grid(column=0, row=2);tk.Label(self.frm_mn1, text="IDTurno").grid(column=0, row=3)
            tk.Label(self.frm_mn1, text="IDOrden").grid(column=0, row=4)
        #Columna 1
            tk.Label(self.frm_mn2, text="Dentro").grid(column=0, row=0);tk.Label(self.frm_mn2, text="En Turno").grid(column=0, row=1)
            tk.Label(self.frm_mn2, text="Hora Entrada").grid(column=0, row=2);tk.Label(self.frm_mn2, text="Hora Salida").grid(column=0, row=3)
            tk.Label(self.frm_mn2, text="Zona Turno").grid(column=0, row=4)
        def entries(self):
            #Columna 2
            self.ficha_en = ttk.Entry(self.frm_mn3, width=20,textvariable=fcha,state=tk.DISABLED);self.ficha_en.grid(column=0, row=0)
            self.idem_en=ttk.Entry(self.frm_mn3, width=20, textvariable=idem,state=tk.DISABLED);self.idem_en.grid(column=0, row=1)
            self.iddentro_en = ttk.Entry(self.frm_mn3, width=20, textvariable=iden,state=tk.DISABLED);self.iddentro_en.grid(column=0, row=2)
            self.idturno_en=ttk.Entry(self.frm_mn3, width=20, textvariable=idturno,state=tk.DISABLED);self.idturno_en.grid(column=0, row=3)
            self.Dentro_en = tk_tools.Led(self.frm_mn4,size=15);self.Dentro_en.grid(column=0, row=0);self.EnTurno_en = tk_tools.Led(self.frm_mn4,size=15)
            self.EnTurno_en.grid(column=0, row=1)
            #Columna 4
            self.HoraSalida_en = ttk.Entry(self.frm_mn4, width=20, textvariable=hsal,state=tk.DISABLED);self.HoraSalida_en.grid(column=0, row=2)
            self.HoraEntrada_en = ttk.Entry(self.frm_mn4, width=20, textvariable=hen,state=tk.DISABLED);self.HoraEntrada_en.grid(column=0, row=3)
            self.ZonaTurno_en = ttk.Entry(self.frm_mn4, width=20, textvariable=zona,state=tk.DISABLED);self.ZonaTurno_en.grid(column=0, row=4)
        def col(self,valor,led):
            if led==0:self.led=self.Dentro_en
            if led==1:self.led=self.EnTurno_en
            self.led.to_red(FALSE);self.led.to_yellow(FALSE);self.led.to_green(FALSE)
            if valor==0:self.led.to_red(TRUE)#Rojo ON
            if valor==2:self.led.to_green(TRUE)#Verde ON
            if valor==3:self.led.to_red(FALSE);self.led.to_yellow(FALSE);self.led.to_green(FALSE)
        def m_emp(self,empl):#Registrar empleado
            #Rellenar entries
            idem.set(empl[0]);fcha.set(empl[1]);zona.set(zon.get())
        def m_den(self,dentro,io):#Registro dentro
            #"""Rellenar entries 
            #y configurar LED concreto"""
            iden.set(dentro[0]);hen.set(dentro[4]);hsal.set(dentro[3])
            if io:self.col(2,0)
            else:self.col(0,0)
        def m_tur(self,turno,io):#Registro turno
            #"""Rellenar entries 
            #y configurar LED concreto"""
            idt.set(turno[0]);iden.set(turno[2]);hen.set(turno[3]);hsal.set(turno[4])
            if io:self.col(2,1)
            else:self.col(0,1)  
#"""Leer,Abrir Reg y Leds"""
class botonera:#botonera margen izqdo(0,0)
    #"""Contiene la información de las tablas
    #y los botones de lectura y consultas"""
    def __init__(self,window):#main
        self.frms(window);self.btns();self.lbls();self.radio()
        self.led = tk_tools.Led(self.frm_b2,size=25);self.led.grid(row=0, column=0, sticky="nw")
    def frms(self,window):#forms
        self.frm_b = tk.Frame(window,relief=tk.FLAT, bd=1);self.frm_b.grid(row=0, column=0, sticky="nw")
        self.frm_b1 = tk.Frame(self.frm_b,relief=tk.FLAT, bd=1);self.frm_b1.grid(row=1, column=0, sticky="ns")
        self.frm_b2 = tk.Frame(self.frm_b,relief=tk.FLAT, bd=1);self.frm_b2.grid(row=0, column=0, sticky="ns")
        self.frm_b3 = tk.Frame(self.frm_b,relief=tk.FLAT, bd=1);self.frm_b3.grid(row=2, column=0, sticky="ns")
        self.frm_b4 = tk.Frame(self.frm_b,relief=tk.FLAT, bd=1);self.frm_b4.grid(row=3, column=0, sticky="ns")
    def btns(self):#botonera
        #"""Leer tarjeta (programable) y
        #abrir consultas (registros)"""
        self.lee = tk.Button(self.frm_b1, text="Leer",command=lee);self.lee.grid(row=0, column=0, sticky="ew", padx=5)
        self.btn_dentro=tk.Button(self.frm_b1, text="Datos",state=tk.ACTIVE,command=registros);self.btn_dentro.grid(row=0, column=1, sticky="ew", padx=5)
    def lbls(self):#etiquetas
        #"""Contiene el nº de empleados dentro"""
        self.lb_ndentro=tk.Label(self.frm_b4);self.lb_ndentro.grid(row=0, column=0, sticky="ns")
        self.lb_den=tk.Label(self.frm_b4,text="Nº dentro ");self.lb_den.grid(row=0, column=0, sticky="ew")
        self.lb_den=tk.Label(self.frm_b4,textvariable=ndentr);self.lb_den.grid(row=0, column=1, sticky="ew")
        self.lb_mac=tk.Label(self.frm_b4,textvariable=dmac);self.lb_mac.grid(row=1, column=0, sticky="ew")
        self.lb_ip=tk.Label(self.frm_b4,textvariable=dip);self.lb_ip.grid(row=2, column=0, sticky="ew")
    def col(self,valor):#acciones led seleccionado
        self.led.to_red(FALSE);self.led.to_yellow(FALSE);self.led.to_green(FALSE)
        if valor==0:self.led.to_red(TRUE)
        if valor==1:self.led.to_yellow(TRUE)#Amarillo ON
        if valor==2:self.led.to_green(TRUE)#Verde ON
        if valor==3:self.led.to_red(FALSE);self.led.to_yellow(FALSE);self.led.to_green(FALSE)
    def radio(self):#modo del lector(F Z)
        self.ck_fb=tk.Radiobutton(self.frm_b3,text="F",variable=check,value=1)#Fábrica
        self.ck2_fb=tk.Radiobutton(self.frm_b3,text="Z",variable=check,value=2)#Zona
        self.ck_fb.grid(row=0, column=0, sticky="ns");self.ck2_fb.grid(row=0, column=1, sticky="ns")
    def limpia(self):#Led OFF y comprueba nº empleados
        check.set(False);check.set(False);self.col(3)  
#""""Para seleccionar la zona"""
class zonas:#selector(1,0).Puede fijarse
    #"""Iniciamos la clase con sus etiquetas
    #y el combobox para seleccionar la zona.
    #La zona seleccionada se puede obtener 
    #con el get y las zonas se pueden crear
    #en la Base de Datos"""
    def __init__(self,window):#main + inicialización
        self.items=StringVar();self.frms(window)
        self.lbls();self.cmbx()
    def frms(self,window):#frames
        self.fr_zon = tk.Frame(window,relief=tk.FLAT, bd=1)
        self.fr_zon.grid(row=1, column=0, sticky="nw")
        self.fr_zon1 = tk.Frame(self.fr_zon,relief=tk.FLAT, bd=1)
        self.fr_zon2 = tk.Frame(self.fr_zon,relief=tk.FLAT, bd=1)
        self.fr_zon1.grid(row=1, column=0, sticky="w")
        self.fr_zon2.grid(row=2, column=0, sticky="w")
    def lbls(self):#definir labels
        self.lb_sel=tk.Label(self.fr_zon);self.lb_sel=tk.Label(self.fr_zon,text="Zona sel",textvariable=self.items)
        self.lb_sel.grid(row=0, column=1, sticky="w")
        #1
        self.lb_den2=tk.Label(self.fr_zon1,text="Zona ");self.lb_den2.grid(row=1, column=0, sticky="w")
        self.lb_den3=tk.Label(self.fr_zon1,textvariable=zona);self.lb_den3.grid(row=1, column=1, sticky="w")
        self.lb_den4=tk.Label(self.fr_zon1,textvariable=self.items);self.lb_den4.grid(row=1, column=2, sticky="w")
        self.lb_den4=tk.Label(self.fr_zon1,textvariable=nz);self.lb_den4.grid(row=1, column=3, sticky="w")
    def cmbx(self):#selector zonas combobox (ajustable según la tabla)
        #en el 2º frame
        self.items=conectores("SELECT * FROM zonas").zonas()
        self.cmbx = ttk.Combobox(self.fr_zon2, values=self.items);self.cmbx.grid(row=0, column=0, sticky="w")
    def get(self):#obtener zona
        valor=self.cmbx.get()
        try:
            ind_sel = self.items.index(valor)+1
            nz.set(ind_sel)
            return ind_sel
        except:
            pass
#"""Funciones asignadas a los botones"""
def adh():#añadir empleado
    #"""Escribimos el empleado
    #del adder y 'limpiamos los
    #entries'"""
    empleado().escribe(fcha2.get())
    add.siempl()
def lee():#lee tarjeta
        #"""Lectura SmartCard"""
        bot.limpia();emp=empleado().p();mon.m_emp(emp)
        #"""Rellenamos las entries y los LED. Iremos actualizando el monitor"""
        if emp[0]:#si hay empleado
            f=fabrica(emp[0])#objeto fábrica(estado)
            if f:#Obtener turno (si está dentro)
                z=zon.get()#obtener zona seleccionada
                #if comprobar(z):
                mon.m_den(f.p(),f.io())#Meter info turno fábrica
                ident=iddentro(emp[0]);t=turno(emp[0],z,ident)
                if t:#si hay turno
                    mon.m_tur(t.p(),t.io())#lector en la dentro
                    idtur=idturno(ident);nz.set(t.numturnos())#obtener nº turnos zona
            #Dependiendo de la ubicación del lector
                if check.get()==1:#Fábrica
                        f.act()#acciones: entrada o salida
                        mon.m_den(f.p(),f.io())#Meter info turno fábrica 
                if check.get()==2:#Turno
                        t.act()#acción
                        mon.m_tur(t.p(),t.io())#lector en la dentro
                        nz.set(t.numturnos())#obtener nº turnos zona
                        o=rellorden(emp[0])#obtener orden
                        if o[0]:#si hay orden-> comprobar operación
                            op=relloporden(emp[0],zona,o[0])
                            if op[0]:
                                orde.meteop(op)
            #Incluir función apertura puerta servo
        else:#no hay(añadir manualmente o bloquear)
            add.noempl()  
#"""Ejecuta automáticamente 
#la ventana pcpal invocando
#la clase"""
vnt()