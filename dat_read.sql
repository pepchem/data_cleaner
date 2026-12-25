-- Seleziona il database del negozio
USE negozio_online;

-- Leggi tutti i prodotti presenti
SELECT * FROM prodotti;
-- 1. Crea un database dedicato al tuo progetto (così non tocchiamo quelli di sistema)
CREATE DATABASE negozio_online;

-- 2. Entra nel nuovo database appena creato
USE negozio_online;

-- 3. Crea la tua tabella dei prodotti
CREATE TABLE prodotti (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    prezzo DECIMAL(10, 2) NOT NULL,
    quantita_magazzino INT DEFAULT 0,
    data_aggiunta TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 4. Inserisci tre prodotti di prova nel magazzino
INSERT INTO prodotti (nome, prezzo, quantita_magazzino) VALUES 
('MacBook Pro Sleeve', 25.99, 15),
('Cavo USB-C Lightning', 12.50, 50),
('Hub USB Multi-porta', 34.00, 8);

-- 5. Chiedi a MySQL di mostrarti la tabella con tutti i dati dentro
SELECT * FROM prodotti;
