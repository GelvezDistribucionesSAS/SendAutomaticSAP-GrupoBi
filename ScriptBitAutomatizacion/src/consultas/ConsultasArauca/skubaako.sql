SELECT DISTINCT
    CONCAT(
        -- 1. Codigo
        ISNULL(RTRIM(LTRIM(A.ArtCod)), ''), '#',
        
        -- 2. Nombre
        ISNULL(RTRIM(LTRIM(A.ArtNom)), ''), '#',
        
        -- 3. TipoReferencia (Fijo)
        'RG', '#',
        
        -- 4. TipoUnidad (Mapeado de la presentación)
        ISNULL((
            SELECT TOP 1 PA.PREARTNOM 
            FROM MantisWebEv3.dbo.ArtPre AA 
            LEFT JOIN MantisWebEv3.dbo.PresentacionArticulos PA ON AA.preartcod = PA.preartcod 
            WHERE AA.ARTSEC = A.ARTSEC
        ), 'UN'), '#',
        
        -- 5. CodigoBarras
        REPLACE(REPLACE(RTRIM(LTRIM(ISNULL(CAST(A.ArtFicTec AS VARCHAR(249)), ''))), CHAR(13), ''), CHAR(10), ''), '#',
        
        -- 6. Compania (Fijo según ejemplo)
        '900828998-4', '#',
        
        -- 7. NombreCompania (Fijo según ejemplo)
        'EDGEWELL PERSONAL CARE COLOMBIA S.A.S.', '#',
        
        -- 8. CodigoCompania (Fijo según ejemplo)
        '900828998-4', '#',
        
        -- 9. CodigoMarca (Mapeado a Grupo de Inventario Mantis)
        ISNULL(CAST(G.InvGruCod AS VARCHAR(20)), ''), '#',
        
        -- 10. Marca (Nombre del Grupo de Inventario)
        ISNULL(G.InvGruNom, ''), '#',
        
        -- 11. CodigoLinea (Mapeado a Subgrupo de Inventario Mantis)
        ISNULL(CAST(SS.InvSubGruCod AS VARCHAR(20)), ''), '#',
        
        -- 12. NombreLinea (Nombre del Subgrupo)
        ISNULL(SS.InvSubGruNom, ''), '#',
        
        -- 13. CodigoCategoria (Mapeado a Familia de Inventario Mantis)
        ISNULL(CAST(FF.InvFamCod AS VARCHAR(20)), ''), '#',
        
        -- 14. NombreCategoria (Nombre de la Familia)
        ISNULL(FF.InvFamNom, ''), '#',
        
        -- 15. CodigoSegmento (Espejo de Familia)
        ISNULL(CAST(FF.InvFamCod AS VARCHAR(20)), ''), '#',
        
        -- 16. NombreSegmento
        ISNULL(FF.InvFamNom, ''), '#',
        
        -- 17. CodigoSubsegmento (Espejo de Familia)
        ISNULL(CAST(FF.InvFamCod AS VARCHAR(20)), ''), '#',
        
        -- 18. NombreSubsegmento
        ISNULL(FF.InvFamNom, ''), '#',
        
        -- 19. FactorConversionUnidad (Fijo)
        '1'
    ) AS TramaProductos
FROM
    MantisWebEv3.dbo.Articulos A
    LEFT JOIN MantisWebEv3.dbo.InventarioFamilia FF ON FF.InvFamCod = A.InvFamCod
    LEFT JOIN MantisWebEv3.dbo.InventarioSubgrupo SS ON SS.InvSubGruCod = FF.InvSubGruCod
    -- CORRECCIÓN 1: Se enlaza el Grupo a través del Subgrupo (SS)
    LEFT JOIN MantisWebEv3.dbo.InventarioGrupo G ON G.InvGruCod = SS.InvGruCod 
WHERE
    -- CORRECCIÓN 2: Se filtra usando el código de grupo desde el Subgrupo (SS)
    SS.InvGruCod IN ('8');