import pandas as pd
from sqlalchemy import create_engine
from mysql.connector import connect
from sqlalchemy.orm import sessionmaker
from fpdf import FPDF
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


"""GENERAR PDF DE CADA UNA DE LAS TABLAS"""

def printe(table):

        connection=connect(
            host="VALOR_OMITIDO",
            user="VALOR_OMITIDO",
            password="VALOR_OMITIDO",
            port = 3306,
            database="VALOR_OMITIDO")

        host = connection.server_host;
        user = connection.user;
        password = connection._password;
        database = connection.database

        connection_url = f'mysql+mysqlconnector://{user}:{password}@{host}/{database}'

        #CREAR MOTOR DE CONEXIÓN
        engine = create_engine(
            connection_url);
        Session = sessionmaker(
            bind=engine);
        session = Session();
        ses=session.connection()

        # LEER TABLE EN UN DATAFRAME
        df = pd.read_sql_table(
            table, con=ses)

        # 4. CREAR PDF
        pdf_filename = f"{table}.pdf";
        doc = SimpleDocTemplate(
            pdf_filename, pagesize=A4)

        elements = [];
        styles = getSampleStyleSheet()

        # 5. TÍTULO
        elements.append(
            Paragraph(
                f"TABLA: {table}", styles["Heading1"]))

        elements.append(
            Spacer(1, 12))

        # 6. CONVERTIR DATAFRAME A LISTA PARA REPORTLAB
        data = [df.columns.tolist()] + df.astype(str).values.tolist()  
        #CONVERTIR A STRING PARA EVITAR ERRORES

        # 7. CREAR TABLE PDF

        #region TABLA
        table = Table(data, repeatRows=1)
        table.setStyle(TableStyle([
            ('BACKGROUND',
            (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR',
            (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN',
            (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME'
             , (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING',
            (0, 0), (-1, 0), 8),
            ('GRID', (0, 0), (-1, -1),
            0.5, colors.black),
        ]))
        elements.append(table)
        #endregion 

        # 8. GUARDAR PDF

        doc.build(elements)

        print(f"✅ PDF generado: {pdf_filename}")

def printer():

    printe('empleados')
    printe('dentro');
    printe('turno');
    printe('orden')

"""GENERAR PDF DE CADA UNA DE LAS TABLAS
Y MOSTRAR UN MENSAJE DE CONFIRMACIÓN"""