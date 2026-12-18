SELECT
    CONCAT(
        -- 1. CodigoCliente
        ISNULL(n.NitIde, ''), '#',
        
        -- 2. CodigoVendedor
        ISNULL(n2.NitIde, ''), '#',
        
        -- 3. Fecha (DDMMYYYY)
        REPLACE(CONVERT(VARCHAR(10), F.FacFec, 103), '/', ''), '#',
        
        -- 4. NumeroDocumento
        ISNULL(CAST(F.FacNro AS VARCHAR(50)), ''), '#',
        
        -- 5. ValorTotalFactura (karvaltotmendes con validación NCR)
        LTRIM(RTRIM(STR(CASE WHEN F.FacTipTra = 'NCR' THEN K.karvaltotmendes * -1 ELSE K.karvaltotmendes END, 18, 5))), '#',
        
        -- 6. ValorFacturadoCasaComercial (Fijo en 0 según ejemplo)
        '0', '#',
        
        -- 7. CodigoSede (Fijo en 1)
        '1', '#',
        
        -- 8. NombreSede
        '1. GELVEZ DISTRIBUCIONES CUCUTA', '#',
        
        -- 9. DireccionEnvio (Mapeado a FacCliSec)
        ISNULL(CAST(F.FacCliSec AS VARCHAR(20)), '')
    ) AS TramaVentas
FROM
    MantisWebEv3.dbo.KARDEX K
    LEFT JOIN MantisWebEv3.dbo.Articulos A ON A.artsec = K.artsec
    LEFT JOIN MantisWebEv3.dbo.InventarioFamilia FF ON FF.InvFamCod = A.InvFamCod
    LEFT JOIN MantisWebEv3.dbo.InventarioSubgrupo SS ON SS.InvSubGruCod = FF.InvSubGruCod
    LEFT JOIN MantisWebEv3.dbo.Factura F ON F.FACSEC = K.FacSec
    LEFT JOIN MantisWebEv3.dbo.Nit n ON n.nitsec = F.FacNitSec
    LEFT JOIN MantisWebEv3.dbo.Vendedores V ON V.VenCod = F.FacVenCod
    LEFT JOIN MantisWebEv3.dbo.Nit n2 ON n2.nitsec = V.VenNitSec
    LEFT JOIN MantisWebEv3.dbo.Cotizaciones1 ct ON ct.CotSec = K.FacSecRem
WHERE
    YEAR(F.FacFec) = 2026
    AND MONTH(F.FacFec) = '{0}' 
    AND F.FacTipTra IN ('FDV', 'NCR')
    AND F.FacEst = 'A'
    AND InvGruCod IN ('8') 
    AND F.FacNitSec <> 19519;