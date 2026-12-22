from tkinter import *;import tkinter as tk;import tkinter.ttk as ttk;import tk_tools
from fabrica import *;from registroempleados import *
"""Contiene la información de las tablas
y los botones de lectura y consultas"""
class botonera:
    def __init__(self,ven,f,c):#main
        self.frm_b = tk.Frame(ven,relief=tk.FLAT, bd=1)
        self.frm_b.grid(row=f, column=c, sticky="ew")      
        self.var()#variables a emplear
        self.btns()#definir botones
        self.led()
        self.lbls()
        self.radio()
        ven.mainloop()
    def btns(self):#botonera
        """Leer tarjeta (programable) y
        abrir consultas (registros)"""
        self.frm_b1 = tk.Frame(self.frm_b,relief=tk.FLAT, bd=1)
        self.frm_b1.grid(row=1, column=0, sticky="ew")
        self.lee = tk.Button(self.frm_b1, text="Leer",command=lee)
        self.lee.grid(row=0, column=0, padx=10)
        self.btn_dentro=tk.Button(self.frm_b1, text="Datos",state=tk.ACTIVE,command=registros)
        self.btn_dentro.grid(row=0, column=1, padx=10)
    def lbls(self):#etiquetas
        """Contiene el nº de empleados dentro"""
        self.frm_b4 = tk.Frame(self.frm_b,relief=tk.FLAT, bd=1)
        self.frm_b4.grid(row=3, column=0)
        self.lb_ndentro=tk.Label(self.frm_b4)
        self.lb_ndentro.grid(row=0, column=0, sticky="ew")
        self.lb_den=tk.Label(self.frm_b4,text="Nº dentro ")
        self.lb_den.grid(row=0, column=0, sticky="ew")
        self.lb_den=tk.Label(self.frm_b4,textvariable=ndentr)
        self.lb_den.grid(row=0, column=1, sticky="ew")
    def col(self,valor):#acciones led seleccionado
        self.led.to_red(FALSE);self.led.to_yellow(FALSE);self.led.to_green(FALSE)
        if valor==0:self.led.to_red(TRUE)
        if valor==1:self.led.to_yellow(TRUE)#Amarillo ON
        if valor==2:self.led.to_green(TRUE)#Verde ON
        if valor==3:self.led.to_red(FALSE)
        self.led.to_yellow(FALSE)
        self.led.to_green(FALSE)
    def radio(self):#modo del lector(F Z)
        self.frm_b3 = tk.Frame(self.frm_b,relief=tk.FLAT, bd=1)
        self.frm_b3.grid(row=2, column=0)
        #Seleccionar si está o no en la fábrica
        self.ck_fb=tk.Radiobutton(self.frm_b3,text="F",variable=check,value=1)#Fábrica
        self.ck2_fb=tk.Radiobutton(self.frm_b3,text="Z",variable=check,value=2)#Zona
        self.ck_fb.grid(row=0, column=0, sticky="ew")
        self.ck2_fb.grid(row=2, column=0, sticky="ew")
    def limpia(self):#Led OFF y comprueba nº empleados
        check.set(False)
        check.set(False)
        self.col(3)
    def var(self):#inicializar variables
            """Variables globales accesibles,
            son las que van a actualizarse 
            automáticamente en las
            entries asignadas"""
            global idem,fcha,idor,hen,hsal,iden,zon
            global ndentr,fcha2,check,idt,dia,zona,nz
            ndentr=tk.IntVar()
            idem=tk.StringVar();fcha=tk.StringVar()
            iden=tk.StringVar();zona=IntVar()
            fcha2=StringVar();check=tk.IntVar(value=0)
            hen=tk.StringVar();hsal=tk.StringVar()
            idt=tk.StringVar();dia=tk.StringVar()
            idor=tk.StringVar();nz=IntVar()
    def led(self):#gestión leds
        self.frm_b2 = tk.Frame(self.frm_b,relief=tk.FLAT, bd=1)
        self.frm_b2.grid(row=0, column=0)
        self.led = tk_tools.Led(self.frm_b2,size=50)
        self.led.grid(row=0, column=0)
    def fz(self):#Consultar si está o no en la fábrica
        if check == 1:return True
        else:return False
    def leer(self):#lectura y exportación empleado
        emp=lee()
        if not emp:
            return False    
        else:
            return emp
def lee():#lee tarjeta
        #Obtener idempleado
        botonera.limpia()#limpiar LED´s
        emp=empleado().p()
        if emp[0]:#hay empleado
            return emp
        else:
             return False        