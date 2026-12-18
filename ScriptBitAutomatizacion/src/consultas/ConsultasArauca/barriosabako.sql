SELECT DISTINCT
    CONCAT(
        -- 1. Codigo (Código del Barrio)
        ISNULL(CAST(BarCod AS VARCHAR(20)), ''), '#',
        
        -- 2. Nombre (Nombre del Barrio limpio de espacios a los lados)
        ISNULL(RTRIM(LTRIM(BarNom)), ''), '#',
        
        -- 3. CodigoMunicipio (Código DANE de la ciudad/municipio asociado al barrio)
        ISNULL(CAST(BarCiuCod AS VARCHAR(20)), '')
    ) AS TramaBarrios
FROM 
    MantisWebEv3.dbo.Barrio;