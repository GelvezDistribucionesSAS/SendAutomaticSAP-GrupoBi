SELECT 
    CONCAT(
        MAX(TA.EndDate), '#', 
        TA.item, '#', 
        SUM(TA.quanty), '#', 
        ISNULL(TA.salpack, 'UN'), '#', -- Si no encuentra unidad, pone 'UN' por defecto
        '1', '#', 
        '1. GELVEZ DISTRIBUCIONES CUCUTA'
    ) AS TramaInventario
FROM (
    SELECT
        -- Formato 103 para obtener DD/MM/YYYY y al reemplazar '/' queda DDMMYYYY (ej: 04052026)
        REPLACE(CONVERT(VARCHAR(10), GETDATE(), 103), '/', '') AS EndDate, 
        
        -- Limpieza del código del producto (item)
        REPLACE(REPLACE(RTRIM(LTRIM(ISNULL(CAST(A.ArtCod AS VARCHAR(249)), ''))), CHAR(13), ''), CHAR(10), '') AS item,
        
        -- Cálculo de la cantidad
        CONVERT(INT, ISNULL((
            SELECT SUM(CASE 
                        WHEN karnat = '+' THEN (karuni + (KARCAJ * KARARTEMB)) 
                        WHEN karnat = '-' THEN (karuni + (KARCAJ * KARARTEMB)) * -1 
                       END)
            FROM kardex K
            LEFT JOIN Factura f ON f.FacSec = k.FacSec
            WHERE f.FacFec BETWEEN '20200101' AND '{0}' -- Nota: Asegúrate de pasar la fecha límite aquí
              AND k.SubBodSucCCSec = 2
              AND f.facest = 'A'
              AND k.artsec = a.artsec
        ), 0)) AS quanty,
        
        -- Unidad de medida
        (
            SELECT TOP 1 PA.PREARTNOM
            FROM ArtPre AA
            LEFT JOIN PresentacionArticulos PA ON AA.preartcod = PA.preartcod
            WHERE AA.ARTSEC = A.ARTSEC
        ) AS salpack, 
        
        A.ArtCod AS coded
    FROM Articulos a
    LEFT JOIN InventarioFamilia FF ON FF.InvFamCod = A.InvFamCod
    LEFT JOIN InventarioSubgrupo SS ON SS.InvSubGruCod = FF.InvSubGruCod
    WHERE InvGruCod IN ('8') 
) AS TA
GROUP BY 
    TA.item, 
    TA.EndDate, 
    TA.salpack;