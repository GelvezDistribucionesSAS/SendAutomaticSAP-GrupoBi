SELECT
    CONCAT(
        'TotalValorVenta#', 
        -- Sumamos el total, multiplicando por -1 si es Nota de Crédito. 
        -- Usamos STR(..., 18, 0) para que lo devuelva como un número entero sin decimales, como en tu ejemplo.
        LTRIM(RTRIM(STR(SUM(CASE WHEN F.factiptra = 'NCR' THEN K.karvaltotmendes * -1 ELSE K.karvaltotmendes END), 18, 2)))
    ) AS DescriptorTotal
FROM
    MantisWebEv3.dbo.KARDEX K
    LEFT JOIN MantisWebEv3.dbo.articulos a ON a.artsec = K.artsec
    LEFT JOIN MantisWebEv3.dbo.InventarioFamilia FF ON FF.InvFamCod = a.InvFamCod
    LEFT JOIN MantisWebEv3.dbo.InventarioSubgrupo SS ON SS.InvSubGruCod = FF.InvSubGruCod
    LEFT JOIN MantisWebEv3.dbo.factura F ON F.FACSEC = K.FacSec
WHERE
    YEAR(F.facfec) = 2026
    AND MONTH(F.facfec) = '{0}'
    AND F.factiptra IN ('FDV', 'NCR')
    AND F.FACEST = 'A'
    AND SS.InvGruCod IN ('8') 
    AND F.facnitsec <> 19519;