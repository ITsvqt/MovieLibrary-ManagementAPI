
drop database MovieLibrary_ManagementAPI;

CREATE DATABASE IF NOT EXISTS `MovieLibrary_ManagementAPI` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_uca1400_ai_ci */;
USE `MovieLibrary_ManagementAPI`;

CREATE TABLE enrichment_statuses(
    enrichment_status_id TINYINT UNSIGNED,
    enrichment_status VARCHAR(20) NOT NULL,

    PRIMARY KEY (enrichment_status_id),
    CONSTRAINT uq_enrichment_status UNIQUE (enrichment_status)
);

CREATE TABLE user_roles(
    role_id TINYINT UNSIGNED,
    role VARCHAR(20) NOT NULL,

    PRIMARY KEY (role_id),
    CONSTRAINT uq_role UNIQUE (role)
);

CREATE TABLE users(
    user_id INT UNSIGNED AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role_id TINYINT UNSIGNED NOT NULL,

    PRIMARY KEY (user_id),
    CONSTRAINT uq_username UNIQUE(username),

    CONSTRAINT FK_user_has_role
        FOREIGN KEY(role_id)
        REFERENCES user_roles(role_id),

    CONSTRAINT chck_username_not_empty
        CHECK (CHAR_LENGTH(TRIM(username)) >= 1),

    CONSTRAINT chck_pass_hash_not_empty
        CHECK (CHAR_LENGTH(TRIM(password_hash)) >= 1)
);


CREATE TABLE directors(
    director_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    director_name VARCHAR(128) NOT NULL,
   
    
    PRIMARY KEY (director_id),
    CONSTRAINT uq_director_name UNIQUE(director_name),

    CONSTRAINT chck_director_name_not_empty
        CHECK (CHAR_LENGTH(TRIM(director_name)) >= 1)
);

CREATE TABLE movies(
	movie_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    title VARCHAR(128) NOT NULL,
    release_year SMALLINT UNSIGNED NOT NULL,
    director_id INT UNSIGNED DEFAULT NULL,
    rating DECIMAL(3,1) DEFAULT NULL,
    enrichment_status_id TINYINT UNSIGNED NOT NULL DEFAULT 1,
    
    
    PRIMARY KEY (movie_id),
    CONSTRAINT uq_title UNIQUE(title, release_year),

    CONSTRAINT FK_movie_has_director
        FOREIGN KEY (director_id)
        REFERENCES directors(director_id)
        ON DELETE SET NULL,

    CONSTRAINT FK_movie_has_enr_status
        FOREIGN KEY (enrichment_status_id)
        REFERENCES enrichment_statuses(enrichment_status_id),

    CONSTRAINT chck_title_not_empty
        CHECK (CHAR_LENGTH(TRIM(title)) >= 1),

    CONSTRAINT chck_rating_range
        CHECK (rating BETWEEN 0 AND 10)
);