from tkinter import *;import tkinter as tk;import tkinter.ttk as ttk;import tk_tools
from fabrica import *
class zonas:
    """Iniciamos la clase con sus etiquetas
    y el combobox para seleccionar la zona.
    La zona seleccionada se puede obtener 
    con el get y las zonas se pueden crear
    en la Base de Datos"""
    def __init__(self,ven,f,c):#main + inicialización
        self.items=StringVar()
        self.fr_zon = tk.Frame(ven,relief=tk.FLAT, bd=1)
        self.fr_zon.grid(row=f, column=c, sticky="nw")
        self.lbls()
        self.cmbx()
        self.ven.mainloop()
    def lbls(self):#definir labels
        self.lb_sel=tk.Label(self.fr_zon)#Zona seleccionada
        self.lb_sel=tk.Label(self.fr_zon,text="Zona sel",textvariable=self.items)
        self.lb_sel.grid(row=0, column=1, sticky="w")
        #1
        self.fr_zon1 = tk.Frame(self.fr_zon,relief=tk.FLAT, bd=1)
        self.fr_zon1.grid(row=1, column=0, sticky="w")
        self.lb_den2=tk.Label(self.fr_zon1,text="Zona ")
        self.lb_den2.grid(row=1, column=0, sticky="w")
        self.lb_den3=tk.Label(self.fr_zon1,textvariable=zona)
        self.lb_den3.grid(row=1, column=1, sticky="w")
        #Zonas disponibles
        self.lb_den4=tk.Label(self.fr_zon1,textvariable=self.items)
        self.lb_den4.grid(row=1, column=2, sticky="w")
        #Nº empleados en la zona
        self.lb_den4=tk.Label(self.fr_zon1,textvariable=nz)
        self.lb_den4.grid(row=1, column=3, sticky="w")
    def cmbx(self):#selector zonas combobox (ajustable según la tabla)
        self.fr_zon2 = tk.Frame(self.fr_zon,relief=tk.FLAT, bd=1)
        self.fr_zon2.grid(row=2, column=0, sticky="w")
        self.items=conectores("SELECT * FROM zonas").zonas()
        self.cmbx = ttk.Combobox(self.fr_zon2, values=self.items)
        self.cmbx.grid(row=0, column=0, sticky="w")
        """Por defecto estará desactivado hasta que se sepa
        si se encuentra dentro o no"""
        self.cmbx['state']=tk.DISABLED
    def get(self):#obtener zona seleccionada
        valor=self.cmbx.get()
        try:
            e=list()
            e.clear()
            ind_sel = self.items.index(valor)+1
            ndentr.set(ndentro())
            e.append(ndentr.get())
            nz.set(numerodentrozona(ind_sel))
            e.append(nz.get())
            return e
        except:
            pass
    def activa(self,bool):#habilitar combobox
        if bool:
              self.cmbx['state']=tk.ACTIVE
        else:
             self.cmbx['state']=tk.DISABLED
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
