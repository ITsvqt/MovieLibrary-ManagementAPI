-- --------------------------------------------------------
-- Host:                         127.0.0.1
-- Server version:               12.3.4-MariaDB-ubu2404 - mariadb.org binary distribution
-- Server OS:                    debian-linux-gnu
-- HeidiSQL Version:             12.23.1.1069
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;


-- Dumping database structure for MovieLibrary_ManagementAPI
CREATE DATABASE IF NOT EXISTS `MovieLibrary_ManagementAPI` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_uca1400_ai_ci */;
USE `MovieLibrary_ManagementAPI`;

-- Dumping structure for table MovieLibrary_ManagementAPI.directors
CREATE TABLE IF NOT EXISTS `directors` (
  `director_id` int(10) unsigned NOT NULL AUTO_INCREMENT,
  `director_name` varchar(128) NOT NULL,
  PRIMARY KEY (`director_id`),
  UNIQUE KEY `uq_director_name` (`director_name`),
  CONSTRAINT `chck_director_name_not_empty` CHECK (char_length(trim(`director_name`)) >= 1)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- Dumping data for table MovieLibrary_ManagementAPI.directors: ~0 rows (approximately)
INSERT INTO `directors` (`director_id`, `director_name`) VALUES
	(1, 'Christopher Nolan'),
	(2, 'Steven Spielberg'),
	(3, 'Quentin Tarantino'),
	(4, 'Martin Scorsese'),
	(5, 'James Cameron'),
	(6, 'Ridley Scott'),
	(7, 'David Fincher'),
	(8, 'Peter Jackson'),
	(9, 'Denis Villeneuve'),
	(10, 'Wes Anderson');

-- Dumping structure for table MovieLibrary_ManagementAPI.enrichment_statuses
CREATE TABLE IF NOT EXISTS `enrichment_statuses` (
  `enrichment_status_id` tinyint(3) unsigned NOT NULL,
  `enrichment_status` varchar(20) NOT NULL,
  PRIMARY KEY (`enrichment_status_id`),
  UNIQUE KEY `uq_enrichment_status` (`enrichment_status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- Dumping data for table MovieLibrary_ManagementAPI.enrichment_statuses: ~0 rows (approximately)
INSERT INTO `enrichment_statuses` (`enrichment_status_id`, `enrichment_status`) VALUES
	(1, 'pending'),
	(2, 'completed'),
	(3, 'not_found'),
	(4, 'failed');

-- Dumping structure for table MovieLibrary_ManagementAPI.movies
CREATE TABLE IF NOT EXISTS `movies` (
  `movie_id` int(10) unsigned NOT NULL AUTO_INCREMENT,
  `title` varchar(128) NOT NULL,
  `release_year` smallint(5) unsigned NOT NULL,
  `director_id` int(10) unsigned DEFAULT NULL,
  `rating` decimal(3,1) DEFAULT NULL,
  `enrichment_status_id` tinyint(3) unsigned NOT NULL DEFAULT 1,
  PRIMARY KEY (`movie_id`),
  UNIQUE KEY `uq_title` (`title`,`release_year`),
  KEY `FK_movie_has_director` (`director_id`),
  KEY `FK_movie_has_enr_status` (`enrichment_status_id`),
  CONSTRAINT `FK_movie_has_director` FOREIGN KEY (`director_id`) REFERENCES `directors` (`director_id`) ON DELETE SET NULL,
  CONSTRAINT `FK_movie_has_enr_status` FOREIGN KEY (`enrichment_status_id`) REFERENCES `enrichment_statuses` (`enrichment_status_id`),
  CONSTRAINT `chck_title_not_empty` CHECK (char_length(trim(`title`)) >= 1),
  CONSTRAINT `chck_rating_range` CHECK (`rating` between 0 and 10)
) ENGINE=InnoDB AUTO_INCREMENT=29 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- Dumping data for table MovieLibrary_ManagementAPI.movies: ~0 rows (approximately)
INSERT INTO `movies` (`movie_id`, `title`, `release_year`, `director_id`, `rating`, `enrichment_status_id`) VALUES
	(1, 'Inception', 2010, 1, 8.8, 1),
	(2, 'Interstellar', 2014, 1, 8.7, 1),
	(3, 'The Dark Knight', 2008, 1, 9.0, 1),
	(4, 'Oppenheimer', 2023, 1, 8.3, 1),
	(5, 'Jurassic Park', 1993, 2, 8.2, 1),
	(6, 'Schindlers List', 1993, 2, 9.0, 1),
	(7, 'Saving Private Ryan', 1998, 2, 8.6, 1),
	(8, 'Pulp Fiction', 1994, 3, 8.9, 1),
	(9, 'Django Unchained', 2012, 3, 8.4, 1),
	(10, 'Goodfellas', 1990, 4, 8.7, 1),
	(11, 'The Departed', 2006, 4, 8.5, 1),
	(12, 'Taxi Driver', 1976, 4, 8.2, 1),
	(13, 'The Wolf of Wall Street', 2013, 4, 8.2, 1),
	(14, 'Shutter Island', 2010, 4, 8.2, 1),
	(15, 'Titanic', 1997, 5, 7.9, 1),
	(16, 'Gladiator', 2000, 6, 8.5, 1),
	(17, 'Alien', 1979, 6, 8.5, 1),
	(18, 'Blade Runner', 1982, 6, 8.1, 1),
	(19, 'Fight Club', 1999, 7, 8.8, 1),
	(20, 'Se7en', 1995, 7, 8.6, 1),
	(21, 'The Lord of the Rings The Fellowship of the Ring', 2001, 8, 8.8, 1),
	(22, 'The Lord of the Rings The Two Towers', 2002, 8, 8.8, 1),
	(23, 'The Lord of the Rings The Return of the King', 2003, 8, 9.0, 1),
	(24, 'King Kong', 2005, 8, 7.2, 1),
	(25, 'Arrival', 2016, 9, 7.9, 1),
	(26, 'Dune', 2021, 9, 8.0, 1),
	(27, 'The Grand Budapest Hotel', 2014, 10, 8.1, 1),
	(28, 'Fantastic Mr Fox', 2009, 10, 7.9, 1);

-- Dumping structure for table MovieLibrary_ManagementAPI.user_roles
CREATE TABLE IF NOT EXISTS `user_roles` (
  `role_id` tinyint(3) unsigned NOT NULL,
  `role` varchar(20) NOT NULL,
  PRIMARY KEY (`role_id`),
  UNIQUE KEY `uq_role` (`role`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- Dumping data for table MovieLibrary_ManagementAPI.user_roles: ~0 rows (approximately)
INSERT INTO `user_roles` (`role_id`, `role`) VALUES
	(1, 'ADMIN'),
	(2, 'USER');

-- Dumping structure for table MovieLibrary_ManagementAPI.users
CREATE TABLE IF NOT EXISTS `users` (
  `user_id` int(10) unsigned NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `role_id` tinyint(3) unsigned NOT NULL,
  PRIMARY KEY (`user_id`),
  UNIQUE KEY `uq_username` (`username`),
  KEY `FK_user_has_role` (`role_id`),
  CONSTRAINT `FK_user_has_role` FOREIGN KEY (`role_id`) REFERENCES `user_roles` (`role_id`),
  CONSTRAINT `chck_username_not_empty` CHECK (char_length(trim(`username`)) >= 1),
  CONSTRAINT `chck_pass_hash_not_empty` CHECK (char_length(trim(`password_hash`)) >= 1)
) ENGINE=InnoDB AUTO_INCREMENT=26 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- Dumping data for table MovieLibrary_ManagementAPI.users: ~0 rows (approximately)
INSERT INTO `users` (`user_id`, `username`, `password_hash`, `role_id`) VALUES
	(1, 'bigboss', '$2b$12$SDdaCfTyTjNIfJYYbVxOKO4wM9TVkNuz1/O2X0ylXx2ila6b9bsWK', 1),
	(2, 'shahov_boss', '$2b$12$iSJB2lXfS47/FBhetqoaA.H3rIjEfaYDq1b61RWdlFjp4ySytATvq', 1),
	(3, 'fang_boss', '$2b$12$0TOxQtx9zyDoZM8fg8wWDuLSW6I9/pI7OI6J6cdPVEJDIijBo9P.u', 1),
	(4, 'cuco_boss', '$2b$12$FkKGAG0V0.XV8yKSdzKeaOo6BT9U0VNmdWnKxw2XQRXMg2a8YFsFu', 1),
	(5, 'finally', '$2b$12$qBczN9/bmJEs1/4vlmCR6unKygeHSIZ7QcXS/tOS5KdmU7sK2BZo2', 2),
	(6, 'ellavator', '$2b$12$cuXrP/R.qAAKXcq2GdE1juHjFDYMi7z5yIb5PnD6VCMFnl7958AW2', 2),
	(7, 'oliversmith', '$2b$12$wOIJXoMJAmAfd2AwQD35/.FEaINXm9kZN0DN1QCiDraZFhdEJaiUa', 2),
	(8, 'justintime', '$2b$12$XkVZku.z90QpT6lREOvEoe7u7oioD.B46QCxBEvsMgYj1PNYvOK12', 2),
	(9, 'sophiaj', '$2b$12$FGVLczMTOx3tZOdEQcCRSOzT9vbRh9kqGbN.aOUcuImGB/XDTVSoO', 2),
	(10, 'lucasbrown', '$2b$12$g3s38IthnxfnzSKvZLnASephdSA/LOohJmHHjnvEN.Ife.tRTK6iC', 2),
	(11, 'pageturner', '$2b$12$5ytKnwRVSA3oFVdi0DNAg.jjacfGzpUm3LMUum1Vq4WVoxaR92qNK', 2),
	(12, 'barrycade', '$2b$12$t3SD00MZ18VMu8UgQr2FXO.N8yHasDaV.HyswVGu/LFh.WgMJkQfC', 2),
	(13, 'emmawilson', '$2b$12$ebzOTk1HvlNig1fMFGf0IuCLtRqk.75MqgXidYOotA//SyWUAmAPK', 2),
	(14, 'danieltaylor', '$2b$12$HTJWh/RyrggqbYRBJCQuLe1iqkcUy8gk6Loikg3ddaa1tUPfLjtfi', 2),
	(15, 'chrispbacon', '$2b$12$Cd/jZ7dUmB5FQP.YsaFlS.IYg9JRS.ly/iiHxm0hPYy0CdlO24Dfe', 2),
	(16, 'isabellam', '$2b$12$kOfM7SMdrlP0oSt8/t8DRu8arbLhvJQPen/9P5XVdlvHnwxcpTRzW', 2),
	(17, 'albebac', '$2b$12$ykCT8qdhq0C6GICwELc3FeSled3TLw3NZl5WM7jn3UlWEJL2RC8rK', 2),
	(18, 'henryanderson', '$2b$12$RNWoCS3JGmuhRS.d6DFP6.gQIQhx5vaftecWJDTl5Gw.72zWguyb.', 2),
	(19, 'ameliathomas', '$2b$12$D9gtQ1ox8ATz48eLrJ5HeOacKK38CQjefQ31.KWSsBwNvJrY8GeK.', 2),
	(20, 'anitabath', '$2b$12$2bvtM.V2Bst32jXFMzkf4esDN6eQIPfFUOsbnOJE4mLu.yqnkkX0q', 2),
	(21, 'benjaminclark', '$2b$12$hBRWhHODAcc2kFDSHnXpKuvcfIOD1f4MZEGLwpZexb8XRk96BzVIe', 2),
	(22, 'salmonella', '$2b$12$rHGBTiOj6Cz1mJTnoysYeO97FKmBH.PH0WkiqrsxshMuzpL1mCaW.', 2),
	(23, 'charlottedavis', '$2b$12$N6YtxOYVsoHzytqfD3Lq7O9ft4cj5nho0wQMsDfaeTEliEOA8AmZm', 2),
	(24, 'mikerchip', '$2b$12$fOM3NWhmAnjaPocXifKGD.WWUeNzgtOGMWXtPBI5S/rs2hRP0OadW', 2),
	(25, 'neva_enouh_pesho', '$2b$12$TkNAdaKSrb8IEh3YjCbbg.O3/8938GE35goH2tGh2t9f20Eh/bluq', 2);

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
