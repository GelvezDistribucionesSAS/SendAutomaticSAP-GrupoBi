SELECT DISTINCT 
    ISNULL(CAST(C.CiuCod AS VARCHAR(20)), '') + '#' + 
    ISNULL(RTRIM(LTRIM(C.CiuNom)), '') AS TramaCiudad
FROM 
    MantisWebEv3.dbo.Ciudad C
WHERE 
    C.CiuCod IN (
        -- Aquí anidamos exactamente la misma lógica de tu consulta de Clientes
        SELECT 
            ISNULL(T1.CliCiuCod, '54001')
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
            ) <> 0
    );