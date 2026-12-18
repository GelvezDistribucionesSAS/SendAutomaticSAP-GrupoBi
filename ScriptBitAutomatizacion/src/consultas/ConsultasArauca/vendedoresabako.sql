SELECT DISTINCT
    CONCAT(
        -- 1. Codigo
        ISNULL(CAST(V.VenCod AS VARCHAR(20)), ''), '#',
        
        -- 2. Nombre (Usamos VenNom directamente de tu tabla)
        ISNULL(RTRIM(LTRIM(V.VenNom)), ''), '#',
        
        -- 3. Ubicacion (Asumo VenDesCom, si no es esta prueba con V.VenAliNegNom)
        ISNULL(CAST(V.VenDesCom AS VARCHAR(50)), 'OTRO'), '#',
        
        -- 4. Cedula (Tomada del documento de identidad en el NIT)
        ISNULL(CAST(N.NitIde AS VARCHAR(20)), ''), '#',
        
        -- 5. CodigoSupervisor (Siempre será 9999 ya que no se tiene supervisor en Mantis)
        '9999'
    ) AS TramaVendedores
FROM 
    MantisWebEv3.dbo.Vendedores V
    LEFT JOIN MantisWebEv3.dbo.Nit N ON V.VenNitSec = N.NitSec
WHERE 
    V.VenEst = 'A'; -- Filtramos solo los vendedores activos