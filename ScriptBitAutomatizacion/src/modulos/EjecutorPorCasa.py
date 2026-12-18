#Importar modulos
import os
from decimal import Decimal
from .Conexion import conexion , conectMantis, conect_Mantis
from .ConvertirData import PasarArreglo, GuardarTexto 
from ..consultas.SalidaData import ReadSQL
from .VariablesGlobales import *
import numpy as np
from ..components.converTextData import ConverText 


class GenerateFiles(ReadSQL):
    """Clase encarga de la generación de los proceso de ejecución  por casa comercial."""
    def __init__(self, house_route, number_house, userFTP, password ,store, schemeDB, DateEnter, monthd, datefin=None):
        self.house_route = house_route
        self.number_house = number_house
        self.userFTP = userFTP
        self.password = password
        self.store = store
        self.DateEnter = DateEnter
        self.monthd = monthd
        self.datefin = datefin
        ReadSQL.__init__(self,schemeDB)

    #Salida de municipios
    def output_municipality(self):
        datos = conexion((self.read_municipalities().format(self.schemeDB)).replace('#','{'))
        datos = PasarArreglo(datos)
        GuardarTexto(datos,os.path.join(RutaGlobal,self.house_route + MUNICIPIOS))
        print('Se genero: '+ MUNICIPIOS)
        
    def output_customers(self):
        text =self.read_customers().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal,self.house_route + CLIENTES))
        print('Se genero: ' + CLIENTES)
    
    def output_inventory(self):
        text =self.read_inventory().format(self.number_house, self.store, self.schemeDB,self.datefin)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal,self.house_route + INVENTARIO))
        print('Se Genero: ' + INVENTARIO)
    
    def output_business_type(self):
        text = self.read_business_type().format(self.schemeDB)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal, self.house_route + TIPOSNEGOCIOS))
        print('Se Genero: ' + TIPOSNEGOCIOS)
    
    def output_totals(self):
        text = self.read_totals().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + TOTALES))
        print('Se Genero: ' + TOTALES)

    def output_sellers(self):
        text = self.read_sellers().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + VENDEDORES))
        print('Se Genero: ' + VENDEDORES)
    
    def output_sales(self):
        text = self.read_sales().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + VENTAS))
        print('Se Genero: ' + VENTAS)

    def output_products(self):
        text = self.read_products().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + SKU))
        print('Se Genero: ' + SKU)
    
    def output_neighborhood(self):
        text = self.read_neighborhood().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + BARRIOS))
        print('Se Genero: ' + BARRIOS)
    
    #Salidas especiales


#Salidas Unilever

    def output_customers_unilever(self):
        text =self.read_customers_unilever().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal,self.house_route + CLIENTES))
        print('Se genero: ' + CLIENTES)
    
    def output_inventory_unilever(self):
        text =self.read_inventory_unilever().format(self.number_house, self.store, self.schemeDB,self.datefin)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal,self.house_route + INVENTARIO))
        print('Se Genero: ' + INVENTARIO)
    
    def output_totals_unilever(self):
        text = self.read_totals_unilever().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + TOTALES))
        print('Se Genero: ' + TOTALES)

    def output_sellers_unilever(self):
        text = self.read_sellers_unilever().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + VENDEDORES))
        print('Se Genero: ' + VENDEDORES)
    
    def output_sales_unilever(self):
        text = self.read_sales_unilever().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + VENTAS))
        print('Se Genero: ' + VENTAS)

    def output_products_unilever(self):
        text = self.read_products_unilever().format(self.number_house, self.store, self.schemeDB, self.DateEnter, self.datefin)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + SKU))
        print('Se Genero: ' + SKU)


#Salida de colgate
    def output_inventory_colgate(self):
        #text =self.read_inventory_colgate().format(self.number_house, self.store, self.schemeDB, self.datefin)
        #data = conexion(text.replace('#','{'))
        data = []
        conect_Mantis()
        #Generar Arauca
        text = self.read_inventory_arauca()
        text = text.format(self.datefin)
        
        data2 = conectMantis(text.replace('#','{'))
        result = np.concatenate((np.array(data),np.array(data2)), axis=None)
        GuardarTexto(result, os.path.join(RutaGlobal, self.house_route + INVENTARIO))
        print('Se Genero: ' + INVENTARIO)

    def output_customers_colgate(self):
        #text =self.read_customers().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        #data = conexion(text.replace('#','{'))
        data = []
        #generar arauca
        text = self.read_customers_arauca()
        data2 = conectMantis(text)
        result = np.concatenate((np.array(data),np.array(data2)), axis=None)
        GuardarTexto(result,os.path.join(RutaGlobal,self.house_route + CLIENTES))
        print('Se genero: ' + CLIENTES)
    
    def output_product_colgate(self):
        #text = self.read_product_colgate().format(self.number_house, self.store, self.DateEnter)
        #data = conexion(text.replace('#','{'))
        data = []
        #Enerar arauca
        text = self.read_sku_arauca()
        print(self.datefin)
        text = text.format(self.datefin)
        data2 = conectMantis(text.replace('#','{'))
        result = np.concatenate((np.array(data),np.array(data2)), axis= None)
        GuardarTexto(result, os.path.join(RutaGlobal, self.house_route + SKU))
        print('Se Genero: ' + SKU)

    def output_sales_colgate(self):
        #text = self.read_sales_colgate().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        #data = conexion(text.replace('#','{'))
        data = []
        #Generar Arauca
        text = self.read_sales_arauca()
        text = text.format(self.monthd)
        data2 = conectMantis(text.replace('#','{'))
        result = np.concatenate((np.array(data),np.array(data2)),axis=None)
        GuardarTexto(result, os.path.join(RutaGlobal, self.house_route + VENTAS))
        print('Se Genero: '+ VENTAS)
    #Total control Colgate
    def output_totales_colgate(self):
        #text = self.read_totales_arauca().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        #data = conexion(text.replace('#','{'))
        data = []
        data = PasarArreglo(data)
        #Generar Arauca
        text = self.read_control_arauca()
        data2 = conectMantis(text.format(self.monthd))
        data2 = PasarArreglo(data2)
        result = float(0) + float(data2[0])
        print(result)
        result = [str('TotalValorVenta{'+str(result))]
        GuardarTexto(result, os.path.join(RutaGlobal, self.house_route + TOTALES))
        print('Se Genero: '+ TOTALES)
    #Generar vendedores
    def output_sellers_colgate(self):
        #text = self.read_sellers().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        #data = conexion(text.replace('#','{'))
        #Generar  vendedores
        data = []
        text = self.read_sellers_arauca()
        text = text.format(self.monthd)
        data2 = conectMantis(text.replace('#','{'))
        result = np.concatenate((np.array(data),np.array(data2)), axis= None)
        GuardarTexto(result, os.path.join(RutaGlobal, self.house_route + VENDEDORES))
        print('Se Genero: ' + VENDEDORES)
    #Generar tipo negocio
    def output_business_type_colgate(self):
        #text = self.read_business_type().format(self.schemeDB)
        #data = conexion(text.replace('#','{'))
        #generar tipo matis
        data= []
        text = self.read_TypeBussiones_arauca()
        data2 = conectMantis(text)
        result = np.concatenate((np.array(data), np.array(data2)), axis= None)
        GuardarTexto(result,os.path.join(RutaGlobal, self.house_route + TIPOSNEGOCIOS))
        print('Se Genero: ' + TIPOSNEGOCIOS)
    
    #Genered Totals

    def output_neighborhood_total(self):
        text = self.read_neighborhood_gelvez().format(self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + BARRIOS))
        print('Se genero: ' + BARRIOS)
        
    def output_customers_total(self):
        text =self.read_cunstomer_gelvez().format(self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal,self.house_route + CLIENTES))
        print('Se genero: ' + CLIENTES)
    
    def output_inventory_total(self):
        text =self.read_inventory_gelvez().format(self.datefin)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal,self.house_route + INVENTARIO))
        print('Se Genero: ' + INVENTARIO)
    
    def output_business_type_total(self):
        text = self.read_bussiones_type_gelvez()
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal, self.house_route + TIPOSNEGOCIOS))
        print('Se Genero: ' + TIPOSNEGOCIOS)
    
    def output_totals_total(self):
        text = self.read_totals_gelvez().format(self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + TOTALES))
        print('Se Genero: ' + TOTALES)

    def output_sellers_total(self):
        text = self.read_sellers_gelvez().format(self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + VENDEDORES))
        print('Se Genero: ' + VENDEDORES)
    
    def output_sales_total(self):
        text = self.read_sales_Gelvez().format(self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + VENTAS))
        print('Se Genero: ' + VENTAS)

    def output_products_total(self):
        text = self.read_products_gelvez().format(self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + SKU))
        print('Se Genero: ' + SKU)
    
    # def output_sellin_total(self):
    #     text = self.read_sellin_gelvez().format(self.DateEnter)
    #     data = conexion(text.replace('#','{'))
    #     data = PasarArreglo(data)
    #     GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + SELLIN))
    #     print('Se Genero: ' + SELLIN)

    #Salida JGB
    
    def output_products_jgb(self):
        text = self.read_products_jgb().format(self.number_house, self.store, self.schemeDB, self.DateEnter, self.datefin)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + SKU))
        print('Se Genero: ' + SKU)

    #Salida Energizer
    
    def output_sales_energizer(self):
        text = self.read_sales_energizer().format(self.number_house, self.store, self.schemeDB, self.DateEnter)
        data = conexion(text.replace('#','{'))
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + VENTAS))
        print('Se Genero: ' + VENTAS)
    
    #Salida de CASAS de ARAUCA
    def customerArauca(self):
        text = ConverText.converTextFormatSQLArauca('clienteGeneral.sql')
        data = conectMantis(text)
        data = PasarArreglo(data)
        GuardarTexto(data, os.path.join(RutaGlobal,self.house_route+ CLIENTES))
        print('Se Genero: ' + CLIENTES)
    
    def iventoryArauca(self):
        text = ConverText.converTextFormatSQLArauca('inventarioGeneral.sql',self.number_house, self.datefin)#lleva Data
        data = conectMantis(text)
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal,self.house_route + INVENTARIO))
        print("Se Genero: " + INVENTARIO)

    def skuArauca(self):
        text = ConverText.converTextFormatSQLArauca('skuGeneral.sql',self.number_house)
        data = conectMantis(text)
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal,self.house_route + SKU))
        print("Se Genero: " + SKU)

    def typeBussionesArauca(self):
        text = ConverText.converTextFormatSQLArauca('TipoNegocioGeneral.sql')
        data = conectMantis(text)
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal,self.house_route + TIPOSNEGOCIOS))
        print("Se Genero: " + TIPOSNEGOCIOS)

    def controlTotalArauca(self):
        text = ConverText.converTextFormatSQLArauca('totalControlGeneral.sql',self.number_house,self.monthd)
        data = conectMantis(text)
        data = PasarArreglo(data)
        print(data[0])
        data[0] = 'TotalValorVenta{'+str(data[0])
        GuardarTexto(data,os.path.join(RutaGlobal,self.house_route + TOTALES))
        print("Se Genero: " + TOTALES)

    def sellersArauca(self):
        text = ConverText.converTextFormatSQLArauca('vendedoresGeneral.sql',self.number_house,self.monthd)
        data = conectMantis(text)
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal,self.house_route + VENDEDORES))
        print("Se Genero: " + VENDEDORES)

    def salesArauca(self):
        text = ConverText.converTextFormatSQLArauca('ventasGeneral.sql',self.number_house,self.monthd)
        data = conectMantis(text)
        data = PasarArreglo(data)
        GuardarTexto(data,os.path.join(RutaGlobal,self.house_route + VENTAS))
        print("Se Genero: " + VENTAS)
    
    # Salidas para ABAKO (Aracua Edgewell)
    def customerAbako(self):
        text = ConverText.converTextFormatSQLArauca('clienteabako.sql')
        data = conectMantis(text)
        data = PasarArreglo(data)
        data.insert(0, "Codigo{Nombre{FechaIngreso{Nit{Direccion{telefono{RepresentanteLegal{CodigoMunicipio{CodigoTipoNegocio{Estrato{CodigoBarrio{CodigoSectorDANE{NombreSectorDANE{CodigoZonaVenta{Longitud{Latitud{DireccionEnvio")
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + 'Clientes.txt'))
        print('Se Genero: Clientes.txt')

    def cityAbako(self):
        text = ConverText.converTextFormatSQLArauca('ciudabako.sql')
        data = conectMantis(text)
        data = PasarArreglo(data)
        data.insert(0, "Codigo{Nombre")
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + 'Municipios.txt'))
        print('Se Genero: Municipios.txt')
        
    def neighborhoodAbako(self):
        text = ConverText.converTextFormatSQLArauca('barriosabako.sql')
        data = conectMantis(text)
        data = PasarArreglo(data)
        data.insert(0, "Codigo{Nombre{CodigoMunicipio")
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + 'Barrios.txt'))
        print('Se Genero: Barrios.txt')

    def inventoryAbako(self):
        text = ConverText.converTextFormatSQLArauca('Inventarioabako.sql', self.datefin)
        data = conectMantis(text)
        data = PasarArreglo(data)
        data.insert(0, "Fecha{CodigoProducto{Cantidad{UnidaddeMedida{CodigoSede{NombreSede")
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + 'Inventario.txt'))
        print("Se Genero: Inventario.txt")
        
    def invoicesAbako(self):
        text = ConverText.converTextFormatSQLArauca('Listado_facturas_abako.sql', self.monthd)
        data = conectMantis(text)
        data = PasarArreglo(data)
        data.insert(0, "CodigoCliente{CodigoVendedor{Fecha{NumeroDocumento{ValorTotalFactura{ValorFacturadoCasaComercial{CodigoSede{NombreSede{DireccionEnvio")
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + 'Listado_de_Facturas.txt'))
        print('Se Genero: Listado_de_Facturas.txt')

    def routesAbako(self):
        text = ConverText.converTextFormatSQLArauca('Rutasabako.sql')
        data = conectMantis(text)
        data = PasarArreglo(data)
        data.insert(0, "CodigoVendedor{CodigoCliente{Mes{DiaSemana{Frecuencia{CodigoSede{NombreSede{DireccionEnvio")
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + 'Rutas.txt'))
        print('Se Genero: Rutas.txt')

    def skuAbako(self):
        text = ConverText.converTextFormatSQLArauca('skubaako.sql')
        data = conectMantis(text)
        data = PasarArreglo(data)
        data.insert(0, "Codigo{Nombre{TipoReferencia{TipoUnidad{CodigoBarras{Compania{NombreCompania{CodigoCompania{CodigoMarca{Marca{CodigoLinea{NombreLinea{CodigoCategoria{NombreCategoria{CodigoSegmento{NombreSegmento{CodigoSubsegmento{NombreSubsegmento{FactorConversionUnidad")
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + 'SKU.txt'))
        print('Se Genero: SKU.txt')

    def businessTypeAbako(self):
        text = ConverText.converTextFormatSQLArauca('TipoNegocioabako.sql')
        data = conectMantis(text)
        data = PasarArreglo(data)
        data.insert(0, "Codigo{Nombre")
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + 'Tipo_de_Negocio.txt'))
        print('Se Genero: Tipo_de_Negocio.txt')

    def controlTotalAbako(self):
        text = ConverText.converTextFormatSQLArauca('totalcontrolabako.sql', self.monthd)
        data = conectMantis(text)
        data = PasarArreglo(data)
        data.insert(0, "DescriptorTotal{Valor")
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + 'Totales_de_Control.txt'))
        print('Se Genero: Totales_de_Control.txt')

    def sellersAbako(self):
        text = ConverText.converTextFormatSQLArauca('vendedoresabako.sql')
        data = conectMantis(text)
        data = PasarArreglo(data)
        data.insert(0, "Codigo{Nombre{Ubicacion{Cedula{CodigoSupervisor")
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + 'Vendedores.txt'))
        print('Se Genero: Vendedores.txt')

    def salesAbako(self):
        text = ConverText.converTextFormatSQLArauca('ventasabako.sql', self.monthd)
        data = conectMantis(text)
        data = PasarArreglo(data)
        data.insert(0, "CodigoCliente{CodigoVendedor{CodigoProducto{Fecha{NumeroDocumento{Cantidad{ValorTotalItemVendido{Tipo{Costo{UnidaddeMedida{NumeroUnicodePedido{CodigoSede{NombreSede{DireccionEnvio")
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + 'Ventas.txt'))
        print('Se Genero: Ventas.txt')

    def supervisorsAbako(self):
        data = ['Codigo{Nombre', '9999{LINDA ISAMAR PIFFANO RIVERA']
        GuardarTexto(data, os.path.join(RutaGlobal, self.house_route + 'Supervisores.txt'))
        print('Se Genero: Supervisores.txt')
