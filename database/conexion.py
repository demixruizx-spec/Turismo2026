import pyodbc

def conectar():
    # Detecta los controladores instalados en tu sistema
    instalados = pyodbc.drivers()
    driver = None
    
    for d in ['ODBC Driver 18 for SQL Server', 'ODBC Driver 17 for SQL Server', 'SQL Server']:
        if d in instalados:
            driver = d
            break
            
    if not driver:
        raise Exception("No se encontró ningún controlador de SQL Server en tu sistema.")

    # Cadena de conexión flexible
    cadena = (
        f"DRIVER={{{driver}}};"
        "SERVER=localhost;"            # Ajusta si usas otro servidor como .\SQLEXPRESS
        "DATABASE=TURISMOPERU_DJRL;"         # Nombre de tu base de datos
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )
    
    return pyodbc.connect(cadena)
