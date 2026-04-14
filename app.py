import sqlite3

conn = sqlite3.connect("instituto.db")

conn.execute(
    """
    CREATE TABLE cursos (
        id INTEGER PRIMARY KEY,
        descripcion TEXT NOT NULL,
        horas INTEGER NOT NULL
    )
    """
)

con.execute(
    """
    INSERT INTO cursos (descripcion,horas)
    VALUES ('Python de 0 a experto' ,40)
    """
)
con.execute(
    """
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    apellidos TEXT NOT NULL,
    fecha_nacimiento DATE NOT NULL
    """
)

conn.execute(
    """
    CREATE TABLE estudiantes (
        id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    apellidos TEXT NOT NULL,
    fecha_nacimiento DATE NOT NULL
    )
    """
)

conn.execute(
    """
    INSERT INTO estudiantes (nombre, apellidos, fecha_nacimiento)
    VALUES
    ('Bruno','Diaz','1980-12-20')
    """
)

conn.commit()

print("\nCURSOS")
cursor = conn.execute("SELECT * FROM cursos")
for row in cursor:
    print(row)
    
print("\nESTUDIANTES")
cursor = conn.execute("SELECT * FROM estudiantes ")
for fila un cursor:
    print(fila)


con.execute(
    """
    CREATE TABLE IF NOT EXISTS inscripciones(
        id INTEGER PRIMARY KEY,
        fecha TEXT NOT NULL,
        curso_id INTEGER NOT NULL,
        estudiantes_id INTEGER NOT NULL,
        FOREIGN KEY (curso_id) REFERENCES cursos (id),
        FOREIGN KEY (estudiantes_id) REFERENCES estudiantes(id)
    )
    """
)

con.execute(
    """
    INSERT INTO inscripciones (fecha, estudiante_id,curso_id)
    VALUES 
    ('2024-10-31',1,1)
    """
)

conn.commit()

print("\nINSCRIPCIONES")
cursor = conn.execute("SELECT * FROM inscripciones")
for fila un cursor:
    print(fila)