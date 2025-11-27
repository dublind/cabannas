CREATE DATABASE IF NOT EXISTS rupert;
USE rupert;

CREATE TABLE clients (
    id_client INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    last_name_p VARCHAR(50) NOT NULL,
    last_name_m VARCHAR(50) NOT NULL,
    rut VARCHAR(12) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15) NOT NULL,
    address VARCHAR(200) NOT NULL,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE collaborators (
    id_collaborator INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    last_name_p VARCHAR(50) NOT NULL,
    last_name_m VARCHAR(50) NOT NULL,
    rut VARCHAR(12) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15) NOT NULL,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role ENUM('admin', 'employee') DEFAULT 'employee',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE cabins (
    id_cabin INT AUTO_INCREMENT PRIMARY KEY,
    capacity INT NOT NULL,
    price_per_night DECIMAL(10,2) NOT NULL,
    status ENUM('DISPONIBLE', 'OCUPADA', 'MANTENIMIENTO', 'LIMPIEZA') DEFAULT 'DISPONIBLE',
    description TEXT,
    amenities TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE reservations (
    id_reservation INT AUTO_INCREMENT PRIMARY KEY,
    id_client INT NOT NULL,
    id_cabin INT NOT NULL,
    id_collaborator INT,
    check_in_date DATE NOT NULL,
    check_out_date DATE NOT NULL,
    guests INT NOT NULL,
    nights INT NOT NULL,
    price_per_night DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL,
    tax DECIMAL(10,2) NOT NULL,
    total DECIMAL(10,2) NOT NULL,
    status ENUM('PENDIENTE', 'CONFIRMADA', 'CANCELADA', 'COMPLETADA') DEFAULT 'PENDIENTE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (id_client) REFERENCES clients(id_client),
    FOREIGN KEY (id_cabin) REFERENCES cabins(id_cabin),
    FOREIGN KEY (id_collaborator) REFERENCES collaborators(id_collaborator)
);

CREATE TABLE payments (
    id_payment INT AUTO_INCREMENT PRIMARY KEY,
    id_reservation INT NOT NULL,
    payment_method ENUM('EFECTIVO', 'TARJETA_DEBITO', 'TARJETA_CREDITO', 'TRANSFERENCIA', 'CHEQUE') NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status ENUM('PENDIENTE', 'COMPLETADO', 'FALLIDO') DEFAULT 'COMPLETADO',
    transaction_reference VARCHAR(100),
    FOREIGN KEY (id_reservation) REFERENCES reservations(id_reservation)
);

CREATE TABLE receipts (
    id_boleta INT AUTO_INCREMENT PRIMARY KEY,
    id_reservation INT NOT NULL,
    id_payment INT NOT NULL,
    razon_social VARCHAR(200) DEFAULT 'Cabañas Rupert Ltda.',
    fecha_emision TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    metodo_pago VARCHAR(50) NOT NULL,
    cliente VARCHAR(200) NOT NULL,
    id_cabana INT NOT NULL,
    id_colaborador INT,
    fecha_ingreso DATE NOT NULL,
    fecha_salida DATE NOT NULL,
    noches INT NOT NULL,
    huespedes INT NOT NULL,
    precio_noche DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL,
    iva_19 DECIMAL(10,2) NOT NULL,
    total DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (id_reservation) REFERENCES reservations(id_reservation),
    FOREIGN KEY (id_payment) REFERENCES payments(id_payment)
);

INSERT INTO cabins (id_cabin, capacity, price_per_night, status, description, amenities) VALUES
(1, 2, 45000.00, 'DISPONIBLE', 'Cabaña romántica para 2 personas', 'Chimenea, Jacuzzi, WiFi'),
(2, 4, 75000.00, 'DISPONIBLE', 'Cabaña familiar para 4 personas', 'Cocina completa, WiFi, TV'),
(3, 6, 95000.00, 'DISPONIBLE', 'Cabaña grande para 6 personas', 'Cocina, Parrilla, WiFi, TV'),
(4, 2, 50000.00, 'DISPONIBLE', 'Cabaña de lujo para 2 personas', 'Jacuzzi privado, Minibar, WiFi'),
(5, 4, 80000.00, 'MANTENIMIENTO', 'Cabaña familiar premium', 'Cocina, Jacuzzi, WiFi, TV'),
(6, 8, 120000.00, 'DISPONIBLE', 'Cabaña para grupos grandes', 'Cocina completa, Parrilla, WiFi'),
(7, 3, 65000.00, 'DISPONIBLE', 'Cabaña intermedia', 'Cocina básica, WiFi'),
(8, 5, 85000.00, 'DISPONIBLE', 'Cabaña familiar extendida', 'Cocina, WiFi, TV, Parrilla');

INSERT INTO collaborators (name, last_name_p, last_name_m, rut, email, phone, username, password, role) VALUES
('Juan', 'González', 'Pérez', '12345678-9', 'juan.gonzalez@cabanas.com', '912345678', 'jgonzalez', 'admin123', 'admin'),
('María', 'Rodríguez', 'Silva', '98765432-1', 'maria.rodriguez@cabanas.com', '987654321', 'mrodriguez', 'emp123', 'employee'),
('Carlos', 'López', 'Morales', '11223344-5', 'carlos.lopez@cabanas.com', '956789123', 'clopez', 'emp456', 'employee');

INSERT INTO clients (name, last_name_p, last_name_m, rut, email, phone, address, username, password) VALUES
('Pedro', 'Martínez', 'García', '16789123-4', 'pedro.martinez@email.com', '912345679', 'Av. Principal 123, Santiago', 'pmartinez', 'cliente123'),
('Ana', 'Fernández', 'López', '15678912-3', 'ana.fernandez@email.com', '987654322', 'Calle Falsa 456, Valparaíso', 'afernandez', 'cliente456'),
('Luis', 'Torres', 'Vargas', '14567891-2', 'luis.torres@email.com', '956789124', 'Los Álamos 789, Viña del Mar', 'ltorres', 'cliente789');

INSERT INTO reservations (id_client, id_cabin, id_collaborator, check_in_date, check_out_date, guests, nights, price_per_night, subtotal, tax, total, status) VALUES
(1, 1, 1, '2024-12-15', '2024-12-17', 2, 2, 45000.00, 90000.00, 17100.00, 107100.00, 'CONFIRMADA'),
(2, 3, 2, '2024-12-20', '2024-12-23', 4, 3, 95000.00, 285000.00, 54150.00, 339150.00, 'PENDIENTE'),
(3, 2, 1, '2024-12-25', '2024-12-28', 3, 3, 75000.00, 225000.00, 42750.00, 267750.00, 'CONFIRMADA');

INSERT INTO payments (id_reservation, payment_method, amount, status, transaction_reference) VALUES
(1, 'TARJETA_CREDITO', 107100.00, 'COMPLETADO', 'TXN001234567'),
(3, 'EFECTIVO', 267750.00, 'COMPLETADO', 'CASH001');

INSERT INTO receipts (id_reservation, id_payment, metodo_pago, cliente, id_cabana, id_colaborador, fecha_ingreso, fecha_salida, noches, huespedes, precio_noche, subtotal, iva_19, total) VALUES
(1, 1, 'TARJETA_CREDITO', 'Pedro Martínez García', 1, 1, '2024-12-15', '2024-12-17', 2, 2, 45000.00, 90000.00, 17100.00, 107100.00),
(3, 2, 'EFECTIVO', 'Luis Torres Vargas', 2, 1, '2024-12-25', '2024-12-28', 3, 3, 75000.00, 225000.00, 42750.00, 267750.00);

CREATE VIEW view_reservations_complete AS
SELECT 
    r.id_reservation,
    CONCAT(c.name, ' ', c.last_name_p, ' ', c.last_name_m) as client_name,
    c.rut as client_rut,
    c.email as client_email,
    r.id_cabin,
    cab.capacity as cabin_capacity,
    r.check_in_date,
    r.check_out_date,
    r.nights,
    r.guests,
    r.total,
    r.status,
    CONCAT(col.name, ' ', col.last_name_p) as collaborator_name
FROM reservations r
JOIN clients c ON r.id_client = c.id_client
JOIN cabins cab ON r.id_cabin = cab.id_cabin
LEFT JOIN collaborators col ON r.id_collaborator = col.id_collaborator;

CREATE VIEW view_monthly_income AS
SELECT 
    YEAR(p.payment_date) as year,
    MONTH(p.payment_date) as month,
    COUNT(*) as total_payments,
    SUM(p.amount) as total_income
FROM payments p
WHERE p.status = 'COMPLETADO'
GROUP BY YEAR(p.payment_date), MONTH(p.payment_date)
ORDER BY year DESC, month DESC;

CREATE VIEW view_cabin_occupancy AS
SELECT 
    c.id_cabin,
    c.capacity,
    c.status,
    COUNT(r.id_reservation) as total_reservations,
    COALESCE(SUM(r.nights), 0) as total_nights_booked
FROM cabins c
LEFT JOIN reservations r ON c.id_cabin = r.id_cabin 
WHERE r.status IN ('CONFIRMADA', 'COMPLETADA')
GROUP BY c.id_cabin, c.capacity, c.status;

DELIMITER //

CREATE PROCEDURE CreateReservation(
    IN p_id_client INT,
    IN p_id_cabin INT,
    IN p_id_collaborator INT,
    IN p_check_in DATE,
    IN p_check_out DATE,
    IN p_guests INT,
    IN p_price_per_night DECIMAL(10,2)
)
BEGIN
    DECLARE v_nights INT;
    DECLARE v_subtotal DECIMAL(10,2);
    DECLARE v_tax DECIMAL(10,2);
    DECLARE v_total DECIMAL(10,2);
    
    SET v_nights = DATEDIFF(p_check_out, p_check_in);
    
    SET v_subtotal = v_nights * p_price_per_night;
    SET v_tax = v_subtotal * 0.19;
    SET v_total = v_subtotal + v_tax;
    
    INSERT INTO reservations (
        id_client, id_cabin, id_collaborator, 
        check_in_date, check_out_date, guests, nights,
        price_per_night, subtotal, tax, total, status
    ) VALUES (
        p_id_client, p_id_cabin, p_id_collaborator,
        p_check_in, p_check_out, p_guests, v_nights,
        p_price_per_night, v_subtotal, v_tax, v_total, 'PENDIENTE'
    );
    
    SELECT LAST_INSERT_ID() as id_reservation;
END //

CREATE FUNCTION CheckCabinAvailability(
    p_id_cabin INT,
    p_check_in DATE,
    p_check_out DATE
) RETURNS BOOLEAN
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_count INT DEFAULT 0;
    
    SELECT COUNT(*)
    INTO v_count
    FROM reservations
    WHERE id_cabin = p_id_cabin
    AND status IN ('CONFIRMADA', 'PENDIENTE')
    AND (
        (check_in_date <= p_check_in AND check_out_date > p_check_in) OR
        (check_in_date < p_check_out AND check_out_date >= p_check_out) OR
        (check_in_date >= p_check_in AND check_out_date <= p_check_out)
    );
    
    RETURN v_count = 0;
END //

DELIMITER ;

CREATE INDEX idx_reservations_dates ON reservations(check_in_date, check_out_date);
CREATE INDEX idx_reservations_client ON reservations(id_client);
CREATE INDEX idx_reservations_cabin ON reservations(id_cabin);
CREATE INDEX idx_reservations_status ON reservations(status);

CREATE INDEX idx_payments_date ON payments(payment_date);
CREATE INDEX idx_payments_method ON payments(payment_method);

CREATE INDEX idx_clients_email ON clients(email);
CREATE INDEX idx_clients_username ON clients(username);

CREATE INDEX idx_collaborators_username ON collaborators(username);

CREATE USER IF NOT EXISTS 'cabanas_app'@'localhost' IDENTIFIED BY 'Cabanas2024!';

GRANT SELECT, INSERT, UPDATE, DELETE ON rupert.* TO 'cabanas_app'@'localhost';
GRANT EXECUTE ON rupert.* TO 'cabanas_app'@'localhost';

FLUSH PRIVILEGES;

SHOW TABLES;

SELECT 'Cabañas' as tabla, COUNT(*) as registros FROM cabins
UNION ALL
SELECT 'Clientes', COUNT(*) FROM clients
UNION ALL
SELECT 'Colaboradores', COUNT(*) FROM collaborators
UNION ALL
SELECT 'Reservas', COUNT(*) FROM reservations
UNION ALL
SELECT 'Pagos', COUNT(*) FROM payments
UNION ALL
SELECT 'Boletas', COUNT(*) FROM receipts;
