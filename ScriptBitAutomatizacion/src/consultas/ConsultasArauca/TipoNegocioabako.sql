SELECT DISTINCT
    CONCAT(
        -- 1. Codigo
        ISNULL(CAST(TipCliCod AS VARCHAR(20)), ''), '#',
        
        -- 2. Nombre
        ISNULL(RTRIM(LTRIM(TipCliNom)), '')
    ) AS TramaTipoCliente
FROM 
    MantisWebEv3.dbo.TipoClientes;