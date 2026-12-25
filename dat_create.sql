

-- Crea il database da zero
CREATE DATABASE negozio_online;

-- Entra nel database
USE negozio_online;

-- Crea la tabella dei prodotti
CREATE TABLE prodotti (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    prezzo DECIMAL(10, 2) NOT NULL,
    quantita_magazzino INT DEFAULT 0,
    data_aggiunta TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Inserisce i dati iniziali di partenza
INSERT INTO prodotti (nome, prezzo, quantita_magazzino) VALUES 
('MacBook Pro Sleeve', 25.99, 15),
('Cavo USB-C Lightning', 12.50, 50),
('Hub USB Multi-porta', 34.00, 8);
