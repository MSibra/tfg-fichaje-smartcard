#Importamos la librería y conectores.py
import tkinter as tk;from tkinter import ttk
from conectores import *
from pdf import*


"""EN ESTA CLASE INVOCABLE SE ABRIRÁ
UNA VENTANA EMERGENTE UNA VEZ PULSADO EL
BOTÓN 'LISTADO' DE LA VENTANA PRINCIPAL.
OTRO OBJETO TKINTER"""

class registros:

    def __init__(self): 
        
        #MAIN

        """SE CREA LA VENTANA, UNA LIBRETA EN
        EL FRAME GLOBAL, DEFINIMOS LA VENTANA 
        Y SUS BOTONES,CREAMOS LOS FRAMES
        Y RELLENAMOS CADA UNA DE LAS PESTAÑAS"""

        self.ven = tk.Tk()
        self.vent();
        self.nb=ttk.Notebook(
            self.frm_mn);

        self.nb.grid(
            row="1",
            sticky="ns",
            pady="10",
            padx="10")

        self.frame1 = ttk.Frame(self.nb);
        self.frame2 = ttk.Frame(self.nb);
        self.frame3 = ttk.Frame(self.nb);
        self.frame4 = ttk.Frame(self.nb)

        self.frame1.grid(sticky="ns")
        self.frame2.grid(sticky="ns")
        self.frame3.grid(sticky="ns")
        self.frame4.grid(sticky="ns")

        self.ntb(conectores(
            "SELECT * FROM empleados").regs(),
                 self.frame1,("Empl","Nom"),
                 ("Empleado","Nombre"),
                 'Empleados')

        self.ntb(conectores(
            "SELECT * FROM dentro").regs(),
                 self.frame2,
                 ("Columna1","Columna2",
                  "Columna3","Columna4",
                  "Columna5"),
                 ("Id","IdDentro",
                  "Zona","Ent","Sal"),
                 'Dentro')

        self.ntb(
            conectores(
                "SELECT * FROM turno").regs(),
            self.frame3,("C1","C2","C3","C4","C5"),
            ("Id","IdDentro","Zona","Ent","Sal"),'Turno')

        self.ntb(
            conectores(
                "SELECT * FROM orden").regs(),self.frame4,
            ("C11","C22","C33","C44","C55"),
            ("idorden","nombre",
             "Zona","empleado",
             "terminada"),'Orden')

        self.ven.mainloop()

    def vent(self):

        #PROPIEDADES

        """EL TÍTULO,FRAME Y LA
        CONFIGURACIÓN DE LAS COLUMNAS"""

        self.ven.title("LISTADOS");

        self.frm_mn = tk.Frame(
            self.ven,
            relief=tk.SOLID)

        self.frm_mn.grid(
            row=0, column=0,
            sticky="w")

        self.btns()

    def btns(self):

        #BOTONES

        """EN ESTE CASO TENEMOS EL DE
        CERRAR, PERO PUEDEN AGREGARSE
        MÁS EN ESTA FUNCIÓN"""

        self.btn_ad = tk.Button(
            self.ven,
           text="Cerrar",
           state=tk.ACTIVE,
           command=self.cierra)

        self.btn_ad.grid(
            row=3,column=0,
            padx=5,pady=5)

        self.btn_pr = tk.Button(
           self.ven,
           text="Print",
           state=tk.ACTIVE,
           command=printea)

        self.btn_pr.grid(
            row=3,column=1,
            padx=5,pady=5)

    """CADA UNA DE LAS PESTAÑAS
    QUE VAN A MOSTRAR CADA UNA
    DE LAS TABLAS A CONSULTAR"""

    def ntb(self,
            r,frame1,
            c1,c2,texto):
        
        #EMPLEADOS

        self.tr = ttk.Treeview(
            frame1,columns=c1)

        """LLAMAMOS A LA FUNCIÓN
       CREADA PREVIAMENTE"""

        self.arbol(self.tr,
                   c1,c2)

        """AGREGAR CADA UNO DE
        LOS ITEMS A LA HOJA
        Y FINALMENTE AÑADIR
       LA PESTAÑA CREADA Y 
       RELLENADA"""

        for item in r:
            
            self.tr.insert(
                '',
               tk.END,
              values=item)

        self.tr.pack(
            side='top',
            anchor="center")

        self.nb.add(
            frame1,
           text=texto,
           sticky="ew")

    def cierra(self):
        
        #FUNCIÓN CERRAR (BOTÓN)

        self.ven.destroy()

    #FUNCIONES

    def arbol(self,
              tr,enc,
              enc2):

        """METER ITEMS
        DE LA TABLA
        EN LA PESTAÑA"""  

        i=0 #INICIALIZAR

        while i<len(enc):

            tr.pack()

            tr.heading(
                enc[i],
                text=enc2[i],
                anchor=tk.CENTER)

            i=i+1

    def array(self,
              comando):

        #ARRAY CON REGISTROS

        r=conectores(
            comando).regs();
        
        return r

"""PARA IMPRIMIR LA
TOTALIDAD DE LOS REGISTROS
DE LAS TABLAS EMPLEADOS,
DENTRO, TURNO Y ORDEN EN
UN ÚNICO BOTÓN Y GENERAR
UN PDF CON CADA UNO DE ELLOS.
PARA SER CONSULTADOS SIN MÁS""" 

def printea():

    """GENERAR PDF DE
    CADA UNA DE LAS 
    TABLAS Y MOSTRAR 
    UN MENSAJE DE 
    CONFIRMACIÓN"""

    printer()

#DEFINICIÓN VARIABLES GLOBALES DE LA CLASE

#region globales
global nb,frm_mn
global btn_ad,reg
global reg2,reg3,ventana
#endregion

#EJECUTAR VENTANA CON EL RUN...

a=pyfile2flowchart(
    'registroempleados.py',
    'export.html')

