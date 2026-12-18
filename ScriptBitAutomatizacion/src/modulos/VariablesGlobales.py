
from datetime import date , timedelta, datetime
import selectors, sys

import sys
import time


""" Este modulo contiene todas las rutas de direcctorios junto con las variables que se van a utilizar de manera continua.
-Archivos de extracción
-Nombre de archivos Nuevos
-Ubicaciones individuales de archivos y carpetas.
 """
############# Ruta de Testing ################################################
#Definción de rutas globales
##RutaGlobal = '/home/ruta/Proyectos/salida/GrupoBit/'
##rutaArauca ="/home/ruta/Proyectos/SendAutomaticSAP-GrupoBi/ScriptBitAutomatizacion/src/consultas/ConsultasArauca/"
##rutaBase = "/home/ruta/Proyectos/SendAutomaticSAP-GrupoBi/ScriptBitAutomatizacion/src/consultas/ConsultasCucuta/"
##rutaCDT = "/home/ruta/Proyectos/SendAutomaticSAP-GrupoBi/ScriptBitAutomatizacion/src/consultas/CDTQuery/"
#########################################################################################
###########Ruta de productiva ###################
#Definción de rutas globales
RutaGlobal = "C:/download-2025.3.17_11.50.53-root-(192.168.0.166)/SendAutomaticSAP-GrupoBi/resultado/"
#Rutas de consulta sql de SalidaData
rutaBase ="C:/download-2025.3.17_11.50.53-root-(192.168.0.166)/SendAutomaticSAP-GrupoBi/ScriptBitAutomatizacion/src/consultas/ConsultasCucuta/"
rutaArauca ="C:/download-2025.3.17_11.50.53-root-(192.168.0.166)/SendAutomaticSAP-GrupoBi/ScriptBitAutomatizacion/src/consultas/ConsultasArauca/"
rutaCDT = "C:/download-2025.3.17_11.50.53-root-(192.168.0.166)/SendAutomaticSAP-GrupoBi/ScriptBitAutomatizacion/src/consultas/CDTQuery/"
#RutaBaseGran = "/GrupoBit/GrupoBit/ScriptBitAutomatizacion/src/consultas/ConsultasGranDistribuidor"
###########################################################################################
#Importación de Diccionarios
fecha = date.today() 
dia = fecha.strftime("%d")
 
#Nombre de archivos globales
MUNICIPIOS = 'Municipios.txt'
CLIENTES = 'Cliente.txt'
INVENTARIO = 'Inventario.txt'
SKU = 'sku.txt'
VENDEDORES = 'Vendedores.txt'
VENTAS = 'Ventas.txt'
ARCHIVOS = 'Barrios.txt'
TIPOSNEGOCIOS= 'TipoNegocio.txt'
TOTALES = 'Totales_Control.txt'
BARRIOS = 'Barrios.txt'
SELLIN = 'SellIn.txt'
#Control data para Generar comprimidos
data = [CLIENTES,INVENTARIO,MUNICIPIOS,SKU,TIPOSNEGOCIOS,TOTALES,VENDEDORES,VENTAS]
dataNestle = [CLIENTES,INVENTARIO,MUNICIPIOS,SKU,TIPOSNEGOCIOS,TOTALES,VENDEDORES,VENTAS,BARRIOS]
dataTotal = [CLIENTES,INVENTARIO,MUNICIPIOS,SKU,TIPOSNEGOCIOS,TOTALES,VENDEDORES,VENTAS,BARRIOS]
dataEdgewell = ['Barrios.txt', 'Clientes.txt', 'Inventario.txt', 'Listado_de_Facturas.txt', 'Municipios.txt', 'Rutas.txt', 'SKU.txt', 'Supervisores.txt', 'Tipo_de_Negocio.txt', 'Totales_de_Control.txt', 'Vendedores.txt', 'Ventas.txt']
#Nombre Globales Unicaciones
Belleza = "BELLEZAEXPRESS_210795/"
CAL_PAÑ_KIMBERLY_210541 = "CAL_PAÑ_KIMBERLY_210541/"
cu_EDGEWELL_209759 = "CUC_EDGEWELL_209759/"
cu_ENERGIZER_210760 = 'CUC_ENERGIZER_210760/'
cu_HDV_208514 = 'CUC_HDV_208514/'
cu_KIMBERLY_208903 = 'CUC_KIMBERLY_208903/'
cu_NESTLE_212385 = 'CUC_NESTLE_212385/'
oc_NESTLE_213563 = 'OCA_NESTLE_213563/'
cu_PAÑ_KIMBERLY_209321 = 'CUC_PAÑ_KIMBERLY_209321/'
gir_EDGWELL_211187 = 'GIR_EDGWELL_211187/'
gir_EVEREADY_210761 = 'GIR_EVEREADY_210761/'
gir_ICH_KIMBERLY_209968 = 'GIR_ICH_KIMBERLY_209968/'
gir_NESTLE_211851 = 'GIR_NESTLE_211851/'
gir_NESTLE_212587 = 'GIR_NESTLE_212587/'
cu_COLGATE_210973 = 'CUC_COLGATE_210973/'
total_GELVEZ = 'GELVEZ_212401/'
Ara_BRINSA = 'BRINSA_213173/'
JGB_213528 = 'JGB_213528/'
JGB_213529 = 'JGB_213529/'
JGB_213376 = 'JGB_213376/'
CDT_Kimberly = 'CDT_Kimberly/'
cu_UNILEVER_213575 = 'CUC_UNILEVER_213575/'
gir_UNILEVER_213576 = 'GIR_UNILEVER_213576/'
ara_UNILEVER_213577 = 'ARA_UNILEVER_213577/'
ara_BELLEZA_211780 = 'ARA_BELLEZA_211780/'

#Entrada de movimiento de fecha 
VarDateSQL= " ADD_DAYS(LAST_DAY(ADD_MONTHS(CURRENT_DATE, -{})),+1) AND ADD_DAYS(TO_VARCHAR(CURRENT_DATE,'YYYYMMDD'), -1 )"
Date  = date.today() #- timedelta(days= 1)
mesDate = Date.month
#Define el inicio del mes
def month_start_control():
    x = datetime.now()
    if x.strftime("%d") == "01":
        return 2
    else:
        return 1

if sys.platform == "win32":
    import msvcrt
else:
    import select
      
def timed_input(prompt="", timeout=5) -> int:
    """
    Espera la entrada del usuario con un tiempo límite.
    Si el usuario no introduce nada en el tiempo especificado, devuelve 0.
    Compatible con Windows y Linux.
    """
    print(prompt, end="", flush=True)

    if sys.platform == "win32":
        start_time = time.time()
        while time.time() - start_time < timeout:
            if msvcrt.kbhit():  # Detecta si hay una tecla presionada
                return input()  # Captura la entrada completa
            time.sleep(0.1)  # Pequeña pausa para evitar uso excesivo de CPU
        return 0  # Retorna 0 si el usuario no ingresó nada
    else:
        sel = select.select([sys.stdin], [], [], timeout)
        if sel[0]:  # Si hay datos en stdin, los lee
            return input()
        return 0  # Si no hubo entrada en el tiempo límite, retorna 0


def control():
    VarFormat = ''
    years = ''
    mes = ''
    if timed_input() == 0:
        oneDay = timedelta(days=1)
        VarFormat = VarDateSQL.format(month_start_control())
        enter = str(Date.strftime("%Y6%m%d"))
        mes = str(Date.strftime("%m"))
        years = str(Date.strftime("%Y"))
        InvetoryValidor = "CURRENT_DATE,-{0}".format(month_start_control())
        datefin = datetime.now()
        dateinit = datefin.replace(day= 1)
        dateformat = datefin.strftime("%d/%m/%Y")
        print(enter)
        print(datefin)
        print(mes)
        return VarFormat, InvetoryValidor, enter , mes, years, datefin.strftime("%Y%m%d"), dateinit.strftime("%Y%m%d"), dateformat
    else: 
        dateinit = input('Fecha incial: ')
        if '-' in dateinit and len(dateinit.split('-')[0]) == 2:
            p = dateinit.split('-')
            dateinit = p[2] + p[1] + p[0]
        elif '/' in dateinit and len(dateinit.split('/')[0]) == 2:
            p = dateinit.split('/')
            dateinit = p[2] + p[1] + p[0]
            
        datefin = input('Fecha Final: ')
        if '-' in datefin and len(datefin.split('-')[0]) == 2:
            p = datefin.split('-')
            datefin = p[2] + p[1] + p[0]
        elif '/' in datefin and len(datefin.split('/')[0]) == 2:
            p = datefin.split('/')
            datefin = p[2] + p[1] + p[0]
            
        dateformat = input("Ingresar fecha final dia/mes/año: ")
        VarFormat = "'{}' AND '{}'".format(dateinit, datefin )
        enter = datefin[0:4]+'6'+datefin[4:8]
        InvetoryValidor = "CURRENT_DATE,-{0}".format(1)
        mes = input('mes: ')
        return VarFormat, InvetoryValidor, enter, mes, years, datefin, dateinit, dateformat
#Estructura de nombres de casa para salidad de archivos comprimidos
#################### Cucuta ##########################################

fecha = Date.strftime("%Y6%m%d")

BellezaCucuta = 'BELLEZAEXPRESS_210795_{}.zip'
EdgewellCucuta = 'EDGEWELL_209759_{}.zip'
EnergeizerCucuta = 'ENERGIZER_210760_{}.zip'
HdvCucuta = 'HDV_208514_{}.zip'
KimberlyIchCucuta = 'KIMBERLY_208903_{}.zip'
NestleCucuta = 'NESTLE_212385_{}.zip'
KimberlyPañCucuta = 'KIMBERLY_209321_{}.zip'
UnileverCucuta = 'UNILEVER_213575_{}.zip'
ColgateCucuta = 'COLGATE_210973_{}.zip'
JGBCucuta = 'JGB_213528_{}.zip'
NestleOcana = 'NESTLE_213563_{}.zip'
###################GranDistribuidor #########################################
JGBGiron = 'JGB_213529_{}.zip'
edgewellGiron = 'EDGEWELL_211187_{}.zip'
energeizerGiron = 'ENERGIZER_210761_{}.zip'
kimberlyIchGiron = 'KIMBERLY_209968_{}.zip'
kimberlyPañGiron = 'KIMBERLY_210541_{}.zip'
nestleGiron = 'NESTLE_211851_{}.zip'
nestleCaliEje = 'NESTLE_212587_{}.zip'
UnileverGiron = 'UNILEVER_213576_{}.zip'
##################TotalGelvez##############################################
totalGelvez = 'GELVEZ_212401_{}.zip'

#######################ARAUCA############################################
brinsaArauca = 'BRINSA_213173_{}.zip'
JGBArauca = 'JGB_213376_{}.zip'
unileverArauca = 'UNILEVER_213577_{}.zip'
bellezaArauca = 'BELLEZAEXPRESS_211780_{}.zip'

       
