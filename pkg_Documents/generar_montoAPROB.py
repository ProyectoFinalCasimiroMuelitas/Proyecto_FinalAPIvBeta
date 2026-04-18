
from fpdf import FPDF
from pymongo import MongoClient
from datetime import datetime
from os import getcwd, makedirs, path

# Datos del presupuesto aprobado
anho= 2026
monto=200000000
codigo = "INCOP-2025-001"


#Conexión con la base de datos
def contextDB():
    conex = MongoClient(host=['127.0.0.1:27017'])
    return conex.fondosLC



#Rutina que genera el pdf
def generarPDF(anno, monto, consecutivo, fecha_emision):
    pdf = FPDF(orientation='P', unit='mm', format='letter')
    pdf.add_page()

    pdf.set_font('Arial', 'B', 14)
    pdf.cell(w=0, h=10, txt='Municipalidad de Puntarenas', border=0, ln=1, align='C')
    pdf.set_font('Arial', '', 11)
    pdf.cell(w=0, h=8, txt='Distribución de Fondos - Ley Caldera N 8461', border=0, ln=1, align='C')
    pdf.ln(5)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(8)

    pdf.set_font('Arial', 'B', 11)
    pdf.cell(w=55, h=8, txt='Consecutivo:', border=0, ln=0)
    pdf.set_font('Arial', '', 11)
    pdf.cell(w=0, h=8, txt=consecutivo, border=0, ln=1)

    pdf.set_font('Arial', 'B', 11)
    pdf.cell(w=55, h=8, txt='Fecha de emisión:', border=0, ln=0)
    pdf.set_font('Arial', '', 11)
    pdf.cell(w=0, h=8, txt=fecha_emision, border=0, ln=1)

    pdf.set_font('Arial', 'B', 11)
    pdf.cell(w=55, h=8, txt='Año presupuestario:', border=0, ln=0)
    pdf.set_font('Arial', '', 11)
    pdf.cell(w=0, h=8, txt=str(anno), border=0, ln=1)

    pdf.ln(5)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(8)

    pdf.set_font('Arial', 'B', 12)
    pdf.cell(w=0, h=8, txt='Monto asignado por INCOP:', border=0, ln=1)
    pdf.ln(2)
    pdf.set_font('Arial', 'B', 14)
    pdf.set_text_color(0, 100, 0)
    pdf.cell(w=0, h=10, txt='C/{:,.2f}'.format(monto), border=0, ln=1, align='C')
    pdf.set_text_color(0, 0, 0)

    pdf.ln(5)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(8)

    pdf.set_font('Arial', 'I', 10)
    pdf.multi_cell(w=0, h=7, txt='De conformidad con el articulo 15 de la Ley Reguladora de la Actividad Portuaria de la Costa del Pacífico (Ley Caldera N 8461), la Municipalidad de Puntarenas declara el monto disponible para distribución entre los beneficiarios del presente año.', border=0, align='J')

    pdf.ln(15)
    pdf.set_font('Arial', '', 11)
    pdf.cell(w=0, h=8, txt='Municipalidad de Puntarenas', border=0, ln=1, align='C')
    return pdf


#Rutina que guarda el pdf
def guardarPDF(pdf, anno):
    carpeta = path.join(getcwd(), 'uploads', 'Documentos')
    makedirs(carpeta, exist_ok=True)
    nombre = f'INCOP_{anno}_monto.pdf'
    ruta = path.join(carpeta, nombre)
    pdf.output(ruta)
    return ruta, nombre


#Rutina que guarda la info en mongo
def guardarEnMongo(anno, monto, codigo, fecha_emision, nombre):
    db = contextDB()
    doc = {
        'anno': anno,
        'monto_incop': monto,
        'consecutivo': codigo,
        'fecha_emision': fecha_emision,
        'nombre_archivo': nombre,
    }
    db.parametros.update_one({'anno': anno}, {'$set': doc}, upsert=True)
    print('Guardado en MongoDB correctamente.')


#Main
if __name__ == '__main__':
    fecha_emision = datetime.now().strftime('%d/%m/%Y')
    pdf = generarPDF(anho, monto, codigo, fecha_emision)
    ruta, nombre = guardarPDF(pdf, anho)
    guardarEnMongo(anho, monto, codigo, fecha_emision, nombre)
    print('Creado')