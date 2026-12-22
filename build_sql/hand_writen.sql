

CREATE TABLE directors(
	director_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
   director_name VARCHAR(128),
   
   
   PRIMARY KEY (director_id),
   CONSTRAINT uq_director_name UNIQUE(director_name)
);

CREATE TABLE moovies(
	moovie_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
   title VARCHAR(128),
   release_date DATE,
   director_id INT UNSIGNED NOT NULL,
   
   
   PRIMARY KEY (moovie_id),
   CONSTRAINT uq_title UNIQUE(title),

   CONSTRAINT FK_moovie_has_director
   	FOREIGN KEY (director_id)
      REFERENCES directors(director_id)
);