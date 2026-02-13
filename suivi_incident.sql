CREATE DATABASE IF NOT EXISTS SUIVI_INCIDENT
    DEFAULT CHARACTER SET = 'utf8mb4';

USE SUIVI_INCIDENT;

DROP TABLE TICKET;
DROP TABLE USER;


CREATE TABLE USER(
    id_user INT PRIMARY KEY AUTO_INCREMENT,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    email VARCHAR(50) NOT NULL UNIQUE,
    role ENUM('admin', 'apprenant', 'staff') NOT NULL DEFAULT 'apprenant',
    mot_de_passe VARCHAR(255) NOT NULL  -- VARCHAR(255) pour bcrypt
);


CREATE TABLE TICKET(
    id_ticket INT PRIMARY KEY AUTO_INCREMENT,
    id_user INT,
    titre VARCHAR(50) NOT NULL,
    statut ENUM('En attente', 'En cours', 'Résolu') DEFAULT 'En attente',
    description VARCHAR(255) NOT NULL,
    urgence ENUM('basse', 'moyenne', 'haute', 'critique') DEFAULT 'moyenne',
    date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_user) REFERENCES USER(id_user) ON DELETE CASCADE
);
