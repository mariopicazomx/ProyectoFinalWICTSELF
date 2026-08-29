CREATE DATABASE IF NOT EXISTS wictself;
USE wictself;

CREATE TABLE doctor (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    especialidad VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE
);

CREATE TABLE paciente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    edad INT NOT NULL,
    telefono VARCHAR(20) NOT NULL
);

CREATE TABLE horario_doctor (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doctor_id INT NOT NULL,
    dia_semana VARCHAR(10) NOT NULL,
    hora_inicio TIME NOT NULL,
    hora_fin TIME NOT NULL,
    FOREIGN KEY (doctor_id) REFERENCES doctor(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    CHECK (hora_inicio < hora_fin)
);

CREATE TABLE cita (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doctor_id INT NOT NULL,
    paciente_id INT NOT NULL,
    fecha DATE NOT NULL,
    hora_inicio TIME NOT NULL,
    hora_fin TIME NOT NULL,
    estatus ENUM('pendiente', 'en_curso', 'completada', 'cancelada') NOT NULL DEFAULT 'pendiente',
    FOREIGN KEY (doctor_id) REFERENCES doctor(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (paciente_id) REFERENCES paciente(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    CHECK (hora_inicio < hora_fin)
);

-- Datos de ejemplo para probar (opcional, puedes borrar esto)
INSERT INTO doctor (nombre, especialidad, email) VALUES
    ('Dra. Ana Ruiz', 'Pediatria', 'ana.ruiz@wictself.com'),
    ('Dr. Luis Mena', 'Cardiologia', 'luis.mena@wictself.com');

INSERT INTO horario_doctor (doctor_id, dia_semana, hora_inicio, hora_fin) VALUES
    (1, 'Lunes', '09:00:00', '14:00:00'),
    (1, 'Miercoles', '09:00:00', '14:00:00'),
    (2, 'Martes', '10:00:00', '16:00:00');
