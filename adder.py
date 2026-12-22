from tkinter import *;import tkinter as tk
import tkinter.ttk as ttk
from fabrica import *
class adder:
        """Programado para que
        esté inicialmente deshabilitado y,
        una vez recibido el token de la no
        existencia de un empleado->habilitar"""
        def __init__(self,ven):#crear nueva ventana
            self.frm_ad = tk.Frame(ven, relief=tk.FLAT,bd=1)
            self.var()
            self.frms()
            self.lbls()
            self.entries()
            self.btns()
        def frms(self):#frames
            self.frm_ad.grid(row=0, column=0, sticky="ns",pady=10,padx=10)
            self.frm_ad1 = tk.Frame(self.frm_ad, relief=tk.FLAT,bd=1)
            self.frm_ad1.grid(row=0, column=0, sticky="ew",pady=10,padx=10)
        def lbls(self):#etiquetas
            tk.Label(self.frm_ad1, text="Ficha").grid(column=0, row=0)
            tk.Label(self.frm_ad1, text="IDEmpleado").grid(column=0, row=1)
            tk.Label(self.frm_ad1, text="EXISTE?").grid(column=0, row=2)
        def entries(self):#entradas
            idem_en = ttk.Entry(self.frm_ad1, width=15, textvariable=idem,state=tk.DISABLED)
            idem_en.grid(column=1, row=1)
            ficha_en = ttk.Entry(self.frm_ad1, width=15, textvariable=fcha2,state=tk.DISABLED)
            ficha_en.grid(column=1, row=0)
        def btns(self):#botones
            self.adh = tk.Button(self.frm_ad1, text="Añadir Empleado",command=self.adh,state=tk.DISABLED)
            self.adh.grid(row=3, column=1, sticky="ew")#...expandir vert.
        def noempl(self):#habilitar
            self.bot.col(0)
            self.adh['state']=tk.ACTIVE
            self.ficha_en['state']=tk.NORMAL
        def siempl(self):#deshabilitar
            self.bot.col(0)
            self.adh['state']=tk.DISABLED
            self.ficha_en['state']=tk.DISABLED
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
        def adh(self):#añadir empleado
            """Escribimos el empleado
            del adder y 'limpiamos los
            entries'"""
            empleado().escribe(fcha2.get())
            self.siempl()#Para leer la volvemos a introducir