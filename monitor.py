from tkinter import *;import tkinter as tk
import tkinter.ttk as ttk;import tk_tools
from fabrica import *
"""Monitor con los datos
 del empleado,dentro,
 turno y orden"""
class monitor:
        def __init__(self,ven,f,c):#crear nueva ventana
            self.frm_mn = tk.Frame(ven,relief=tk.FLAT,bd=1)
            self.frm_mn.grid(row=f, column=c, sticky="ns")
            self.var()
            self.lbls()
            self.entries()
        def lbls(self):
        #Columna 0:ficha,empleado,dentro,turno,orden
            self.frm_mn1 = tk.Frame(self.frm_mn, relief=tk.FLAT,bd=1)
            self.frm_mn1.grid(row=0, column=1, sticky="ns")
            tk.Label(self.frm_mn1, text="Ficha").grid(column=0, row=0)
            tk.Label(self.frm_mn1, text="IDEmpleado").grid(column=0, row=1)
            tk.Label(self.frm_mn1, text="IDDentro").grid(column=0, row=2)
            tk.Label(self.frm_mn1, text="IDTurno").grid(column=0, row=3)
            tk.Label(self.frm_mn1, text="IDOrden").grid(column=0, row=4)
        #Columna 1
            self.frm_mn2 = tk.Frame(self.frm_mn, relief=tk.FLAT,bd=1)
            self.frm_mn2.grid(row=0, column=3, sticky="ns")
            tk.Label(self.frm_mn2, text="Dentro").grid(column=0, row=0)
            tk.Label(self.frm_mn2, text="En Turno").grid(column=0, row=1)
            tk.Label(self.frm_mn2, text="Hora Entrada").grid(column=0, row=2)
            tk.Label(self.frm_mn2, text="Hora Salida").grid(column=0, row=3)
            tk.Label(self.frm_mn2, text="Zona Turno").grid(column=0, row=4)
        def entries(self):
            #Columna 2
            self.frm_mn3 = tk.Frame(self.frm_mn, relief=tk.FLAT,bd=1)
            self.frm_mn3.grid(row=0, column=2, sticky="ns")
            self.ficha_en = ttk.Entry(self.frm_mn3, width=20,textvariable=self.fcha,state=tk.DISABLED)
            self.ficha_en.grid(column=0, row=0)
            self.idem_en=ttk.Entry(self.frm_mn3, width=20, textvariable=self.idem,state=tk.DISABLED)
            self.idem_en.grid(column=0, row=1)
            self.iddentro_en = ttk.Entry(self.frm_mn3, width=20, textvariable=self.iden,state=tk.DISABLED)
            self.iddentro_en.grid(column=0, row=2)
            self.idturno_en=ttk.Entry(self.frm_mn3, width=20, textvariable=idturno,state=tk.DISABLED)
            self.idturno_en.grid(column=0, row=3)
            self.Dentro_en = tk_tools.Led(self.frm_mn4,size=15);self.Dentro_en.grid(column=0, row=0)
            self.EnTurno_en = tk_tools.Led(self.frm_mn4,size=15)
            self.EnTurno_en.grid(column=0, row=1)
            #Columna 3
            self.frm_mn4 = tk.Frame(self.frm_mn, relief=tk.FLAT,bd=1)
            self.frm_mn4.grid(row=0, column=4, sticky="ns")
            self.HoraSalida_en = ttk.Entry(self.frm_mn4, width=20, textvariable=self.hsal,state=tk.DISABLED)
            self.HoraSalida_en.grid(column=0, row=2)
            self.HoraEntrada_en = ttk.Entry(self.frm_mn4, width=20, textvariable=self.hen,state=tk.DISABLED)
            self.HoraEntrada_en.grid(column=0, row=3)
            self.ZonaTurno_en = ttk.Entry(self.frm_mn4, width=20, textvariable=self.zona,state=tk.DISABLED)
            self.ZonaTurno_en.grid(column=0, row=4)
        def col(self,valor,led):
            if led==0:self.led=self.Dentro_en
            if led==1:self.led=self.EnTurno_en
            self.led.to_red(FALSE);self.led.to_yellow(FALSE);self.led.to_green(FALSE)
            if valor==0:self.led.to_red(TRUE)#Rojo ON
            if valor==2:self.led.to_green(TRUE)#Verde ON
            if valor==3:self.led.to_red(FALSE);self.led.to_yellow(FALSE);self.led.to_green(FALSE)
        def m_emp(self,empl,zona):#Registrar empleado
            #Rellenar entries
            self.idem.set(empl[0])
            self.fcha.set(empl[1])
            self.zona.set(zona)
        def m_den(self,dentro,io):#Registro dentro
            """Rellenar entries 
            y configurar LED concreto"""
            self.iden.set(dentro[0])
            self.hen.set(dentro[3])
            self.hsal.set(dentro[4])
            if io:self.col(2,0)
            else:self.col(0,0)
        def m_tur(self,turno,io):#Registro turno
            """Rellenar entries 
            y configurar LED concreto"""
            self.idt.set(turno[0])
            self.iden.set(turno[2])
            self.hen.set(turno[3])
            self.hsal.set(turno[4])
            if io:self.col(2,1)
            else:self.col(0,1)
        def var(self):#inicializar variables
            """Variables globales accesibles,
            son las que van a actualizarse 
            automáticamente en las
            entries asignadas"""
            self.ndentr=tk.IntVar()
            self.idem=tk.StringVar();self.fcha=tk.StringVar()
            self.iden=tk.StringVar();self.zona=IntVar()
            self.fcha2=StringVar();self.check=tk.IntVar(value=0)
            self.hen=tk.StringVar();self.hsal=tk.StringVar()
            self.idt=tk.StringVar();self.dia=tk.StringVar()
            self.idor=tk.StringVar();self.nz=IntVar()
