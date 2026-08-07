-- 1. Procedimiento almacenado para Listar Personas
CREATE OR ALTER PROCEDURE djrl.sp_ListarPersonas
AS
BEGIN
    SELECT id_persona, tipo_persona, nombres, apaterno, amaterno, estado
    FROM djrl.persona;
END;
GO

-- 2. Procedimiento almacenado para Listar Clientes
CREATE OR ALTER PROCEDURE djrl.sp_ListarClientes
AS
BEGIN
    SELECT p.id_persona, p.tipo_persona, nombres, apaterno, amaterno, estado
    FROM djrl.persona p
    INNER JOIN djrl.cliente c ON p.id_persona = c.id_persona;
END;
GO

-- 3. Procedimiento almacenado para Registrar una Persona
CREATE OR ALTER PROCEDURE djrl.sp_insertarPersona
    @tipo_persona VARCHAR(1),
    @nombres VARCHAR(100),
    @apaterno VARCHAR(100),
    @amaterno VARCHAR(100),
    @razon_social VARCHAR(150),
    @nombre_comercial VARCHAR(150), 
    @id_tipo_documento INT, 
    @numero_documento VARCHAR(20), 
    @telefono VARCHAR(15),
    @email VARCHAR(100),
    @id_nacionalidad INT,
    @estado VARCHAR(20)
AS
BEGIN 
    BEGIN TRY
        INSERT INTO djrl.persona (
            tipo_persona, nombres, apaterno, amaterno, 
            razon_social, nombre_comercial, id_tipo_documento, 
            numero_documento, telefono, email, id_nacionalidad, estado
        )
        VALUES (
            @tipo_persona, @nombres, @apaterno, @amaterno,  
            @razon_social, @nombre_comercial, @id_tipo_documento, 
            @numero_documento, @telefono, @email, @id_nacionalidad, @estado
        );
        PRINT 'Persona Registrada Correctamente';
    END TRY
    BEGIN CATCH
        SELECT ERROR_MESSAGE();
    END CATCH
END;
GO