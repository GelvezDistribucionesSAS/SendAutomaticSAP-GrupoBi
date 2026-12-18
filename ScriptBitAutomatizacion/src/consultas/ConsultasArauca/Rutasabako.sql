SELECT 
    -- 1. CodigoVendedor
    ISNULL(V_Nit.NitIde, CAST(CV.VenCod AS VARCHAR(20))) + '#' + 
    
    -- 2. CodigoCliente 
    ISNULL(C_Nit.NitIde, '') + '#' + 
    
    -- 3. Mes (Fijo en 4)
    '4' + '#' + 
    
    -- 4. DiaSemana 
    CAST(Dias.DiaSemana AS VARCHAR(1)) + '#' + 
    
    -- 5. Frecuencia
    ISNULL(CAST(CV.CliIntFre AS VARCHAR(10)), '') + '#' + 
    
    -- 6. CodigoSede 
    '1' + '#' + 
    
    -- 7. NombreSede 
    '1. GELVEZ DISTRIBUCIONES CUCUTA' + '#' + 
    
    -- 8. DireccionEnvio 
    ISNULL(CAST(C.CliSec AS VARCHAR(20)), '') AS TramaRutas

FROM 
    MantisWebEv3.dbo.ClientesVendedores CV
    INNER JOIN MantisWebEv3.dbo.Clientes C ON CV.NitSec = C.NitSec AND CV.CliSec = C.CliSec
    LEFT JOIN MantisWebEv3.dbo.Nit C_Nit ON C.NitSec = C_Nit.NitSec
    LEFT JOIN MantisWebEv3.dbo.Vendedores V ON CV.VenCod = V.VenCod
    LEFT JOIN MantisWebEv3.dbo.Nit V_Nit ON V.VenNitSec = V_Nit.NitSec
    CROSS APPLY (
        -- Convertimos explícitamente a VARCHAR para evitar cualquier otro conflicto de tipos
        SELECT 2 AS DiaSemana, CAST(CV.CliIntLun AS VARCHAR(1)) AS Activo UNION ALL
        SELECT 3, CAST(CV.CliIntMar AS VARCHAR(1)) UNION ALL
        SELECT 4, CAST(CV.CliIntMie AS VARCHAR(1)) UNION ALL
        SELECT 5, CAST(CV.CliIntJue AS VARCHAR(1)) UNION ALL
        SELECT 6, CAST(CV.CliIntVie AS VARCHAR(1)) UNION ALL
        SELECT 7, CAST(CV.CliInSab AS VARCHAR(1)) UNION ALL
        SELECT 1, CAST(CV.CliIntDom AS VARCHAR(1))
    ) AS Dias
WHERE 
    -- CORRECCIÓN AQUÍ: Evaluamos texto ('S' de Sí) en lugar de un número entero
    Dias.Activo IN ('S', 'Y', '1') 
    
    AND ISNULL (
        (
            SELECT SUM(k.karvaltotMenDes)
            FROM MantisWebEv3.dbo.Kardex k
            LEFT JOIN MantisWebEv3.dbo.Factura f ON f.FacSec = k.FacSec
            WHERE f.FacTipTra in ('FDV','NCR')
            AND YEAR (f.FacSec) >= 2022
            AND f.FacNitSec = C.NitSec
        ), 0
    ) <> 0;