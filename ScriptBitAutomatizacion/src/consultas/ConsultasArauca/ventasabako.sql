SELECT
    CONCAT(
        -- 1. CodigoCliente (Identificación del NIT)
        ISNULL(n.NitIde, ''), '#',
        
        -- 2. CodigoVendedor (Mapeado a VenCod para que devuelva códigos cortos como 63, 50, etc.)
        ISNULL(CAST(V.VenCod AS VARCHAR(20)), ''), '#',
        
        -- 3. CodigoProducto (Mapeado a ArtCod para que devuelva 150061)
        ISNULL(RTRIM(LTRIM(a.ArtCod)), ''), '#',
        
        -- 4. Fecha (Formato DDMMYYYY)
        RTRIM(CAST(REPLACE(CONVERT(VARCHAR(10), F.facfec, 103), '/', '') AS VARCHAR(20))), '#',
        
        -- 5. NumeroDocumento
        ISNULL(CAST(F.facnro AS VARCHAR(50)), ''), '#',
        
        -- 6. Cantidad (Negativo si es Nota de Crédito)
        LTRIM(RTRIM(STR((K.KarUni + (K.karcaj * K.karartemb)) * CASE WHEN F.factiptra = 'NCR' THEN -1 ELSE 1 END))), '#',
        
        -- 7. ValorTotalItemVendido (Con 5 decimales)
        LTRIM(RTRIM(STR(CASE WHEN F.factiptra = 'NCR' THEN K.karvaltotmendes * -1 ELSE K.karvaltotmendes END, 18, 5))), '#',
        
        -- 8. Tipo (0 = Venta Normal, 1 = Nota Crédito)
        CASE WHEN F.factiptra = 'NCR' THEN '1' ELSE '0' END, '#',
        
        -- 9. Costo (Costo unitario karpre multiplicado por la cantidad de la línea, con 5 decimales)
        LTRIM(RTRIM(STR(
            CASE WHEN F.factiptra = 'NCR' 
                 THEN (K.karpre * (K.karuni + (K.karcaj * K.karartemb))) * -1 
                 ELSE (K.karpre * (K.karuni + (K.karcaj * K.karartemb))) 
            END, 18, 5
        ))), '#',
        
        -- 10. UnidaddeMedida (Se extrae de la presentación del artículo)
        ISNULL((
            SELECT TOP 1 PA.PREARTNOM 
            FROM MantisWebEv3.dbo.ArtPre AA 
            LEFT JOIN MantisWebEv3.dbo.PresentacionArticulos PA ON AA.preartcod = PA.preartcod 
            WHERE AA.ARTSEC = a.ARTSEC
        ), 'UN'), '#',
        
        -- 11. NumeroUnicodePedido (Espejo de la factura según el ejemplo)
        ISNULL(CAST(F.facnro AS VARCHAR(50)), ''), '#',
        
        -- 12. CodigoSede (Fijo)
        '1', '#',
        
        -- 13. NombreSede (Fijo)
        '1. GELVEZ DISTRIBUCIONES CUCUTA', '#',
        
        -- 14. DireccionEnvio (Mapeado al consecutivo del cliente FacCliSec)
        ISNULL(CAST(F.FacCliSec AS VARCHAR(20)), '')
    ) AS TramaDetalleVenta
FROM
    MantisWebEv3.dbo.KARDEX K
    LEFT JOIN MantisWebEv3.dbo.articulos a ON a.artsec = K.artsec
    LEFT JOIN MantisWebEv3.dbo.InventarioFamilia FF ON FF.InvFamCod = a.InvFamCod
    LEFT JOIN MantisWebEv3.dbo.InventarioSubgrupo SS ON SS.InvSubGruCod = FF.InvSubGruCod
    LEFT JOIN MantisWebEv3.dbo.factura F ON F.FACSEC = K.FacSec
    LEFT JOIN MantisWebEv3.dbo.nit n ON n.nitsec = F.FacNitSec
    LEFT JOIN MantisWebEv3.dbo.Vendedores V ON V.VenCod = F.FacVenCod
    LEFT JOIN MantisWebEv3.dbo.nit n2 ON n2.nitsec = V.VenNitSec
    LEFT JOIN MantisWebEv3.dbo.Cotizaciones1 ct ON ct.CotSec = K.FacSecRem
WHERE
    YEAR(F.facfec) = 2026
    AND MONTH(F.facfec) = '{0}'
    AND F.factiptra IN ('FDV', 'NCR')
    AND F.FACEST = 'A'
    AND SS.InvGruCod IN ('8') 
    AND F.facnitsec <> 19519;