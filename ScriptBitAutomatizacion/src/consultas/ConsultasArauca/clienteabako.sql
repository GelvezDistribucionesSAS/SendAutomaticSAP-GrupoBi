SELECT DISTINCT 
    -- 1. Codigo
    ISNULL(CAST(T2.NitIde AS VARCHAR(50)), '') + '#' + 
    
    -- 2. Nombre
    ISNULL(RTRIM(LTRIM(T1.CliNom)), '') + '#' + 
    
    -- 3. FechaIngreso (Formato DD/MM/YYYY)
    ISNULL(CONVERT(VARCHAR(10), T1.CliFecIng, 103), '') + '#' + 
    
    -- 4. Nit (Si deseas omitirlo como en el ejemplo, puedes cambiar T2.NitIde por 'DATO OMITIDO POR EL DISTRIBUIDOR')
    ISNULL(CAST(T2.NitIde AS VARCHAR(50)), 'DATO OMITIDO POR EL DISTRIBUIDOR') + '#' + 
    
    -- 5. Direccion
    ISNULL(RTRIM(REPLACE(REPLACE(SUBSTRING(T1.CliDir, 1, 50), '|', ' '), '  ', ' ')), 'DATO OMITIDO POR EL DISTRIBUIDOR') + '#' + 
    
    -- 6. telefono
    ISNULL(REPLACE(REPLACE(T1.CliTel, '-', ''), ' ', ''), 'DATO OMITIDO POR EL DISTRIBUIDOR') + '#' + 
    
    -- 7. RepresentanteLegal
    ISNULL(RTRIM(LTRIM(T1.CliRep)), 'SIN REPRESENTANTE') + '#' + 
    
    -- 8. CodigoMunicipio (Por defecto 54001 si está nulo)
    ISNULL(CAST(T1.CliCiuCod AS VARCHAR(10)), '54001') + '#' + 
    
    -- 9. CodigoTipoNegocio
    ISNULL(CAST(T1.TipCliCod AS VARCHAR(10)), '') + '#' + 
    
    -- 10. Estrato (Mapeado a CliEstSocEco, o 3 por defecto)
    ISNULL(CAST(T1.CliEstSocEco AS VARCHAR(10)), '3') + '#' + 
    
    -- 11. CodigoBarrio
    ISNULL(CAST(T1.BarCod AS VARCHAR(10)), '') + '#' + 
    
    -- 12. CodigoSectorDANE (Espacio en blanco según tu ejemplo)
    ' ' + '#' + 
    
    -- 13. NombreSectorDANE (Espacio en blanco según tu ejemplo)
    ' ' + '#' + 
    
    -- 14. CodigoZonaVenta
    ISNULL(CAST(T1.ZonCod AS VARCHAR(10)), '') + '#' + 
    
    -- 15. Longitud (0 según tu ejemplo)
    '0' + '#' + 
    
    -- 16. Latitud (0 según tu ejemplo)
    '0' + '#' + 
    
    -- 17. DireccionEnvio (Mapeado a CliSec consecutivo según tu ejemplo)
    ISNULL(CAST(T1.CliSec AS VARCHAR(20)), '') AS TramaDato

FROM
    MantisWebEv3.dbo.Clientes T1
    LEFT JOIN MantisWebEv3.dbo.Nit T2 ON T1.NitSec = T2.NitSec
WHERE
    ISNULL (
        (
            SELECT
                SUM(k.karvaltotMenDes)
            FROM
                MantisWebEv3.dbo.Kardex k
                LEFT JOIN MantisWebEv3.dbo.Factura f ON f.FacSec = k.FacSec
            WHERE
                f.FacTipTra in ('FDV','NCR')
                AND YEAR (f.FacSec) >= 2022
                AND f.FacNitSec = T2.NitSec
        ),
        0
    ) <> 0;