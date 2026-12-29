
INSERT INTO 
    enrichment_statuses (enrichment_status_id, enrichment_status)
VALUES
    (1, 'pending'),
    (2, 'completed'),
    (3, 'not_found'),
    (4, 'failed')`
;


INSERT INTO 
    user_roles (role_id, role)
VALUES 
    (1, 'ADMIN'),
    (2, 'USER')
;


INSERT INTO 
    users(user_id, username, password_hash, role_id)
VALUES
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
    (25, 'neva_enouh_pesho', '$2b$12$TkNAdaKSrb8IEh3YjCbbg.O3/8938GE35goH2tGh2t9f20Eh/bluq', 2)
;


-- Seed directors
INSERT INTO 
    directors (director_name)
VALUES
    ('Christopher Nolan'),
    ('Steven Spielberg'),
    ('Quentin Tarantino'),
    ('Martin Scorsese'),
    ('James Cameron'),
    ('Ridley Scott'),
    ('David Fincher'),
    ('Peter Jackson'),
    ('Denis Villeneuve'),
    ('Wes Anderson')
;


-- Seed movies
-- enrichment_status_id defaults to 1
INSERT INTO
    movies (title, release_year, director_id, rating)
VALUES
    -- Christopher Nolan 
    ('Inception', 2010, 1, 8.8),
    ('Interstellar', 2014, 1, 8.7),
    ('The Dark Knight', 2008, 1, 9.0),
    ('Oppenheimer', 2023, 1, 8.3),

    -- Steven Spielberg 
    ('Jurassic Park', 1993, 2, 8.2),
    ('Schindlers List', 1993, 2, 9.0),
    ('Saving Private Ryan', 1998, 2, 8.6),

    -- Quentin Tarantino 
    ('Pulp Fiction', 1994, 3, 8.9),
    ('Django Unchained', 2012, 3, 8.4),

    -- Martin Scorsese 
    ('Goodfellas', 1990, 4, 8.7),
    ('The Departed', 2006, 4, 8.5),
    ('Taxi Driver', 1976, 4, 8.2),
    ('The Wolf of Wall Street', 2013, 4, 8.2),
    ('Shutter Island', 2010, 4, 8.2),

    -- James Cameron
    ('Titanic', 1997, 5, 7.9),

    -- Ridley Scott 
    ('Gladiator', 2000, 6, 8.5),
    ('Alien', 1979, 6, 8.5),
    ('Blade Runner', 1982, 6, 8.1),

    -- David Fincher 
    ('Fight Club', 1999, 7, 8.8),
    ('Se7en', 1995, 7, 8.6),

    -- Peter Jackson 
    ('The Lord of the Rings The Fellowship of the Ring', 2001, 8, 8.8),
    ('The Lord of the Rings The Two Towers', 2002, 8, 8.8),
    ('The Lord of the Rings The Return of the King', 2003, 8, 9.0),
    ('King Kong', 2005, 8, 7.2),

    -- Denis Villeneuve 
    ('Arrival', 2016, 9, 7.9),
    ('Dune', 2021, 9, 8.0),

    -- Wes Anderson 
    ('The Grand Budapest Hotel', 2014, 10, 8.1),
    ('Fantastic Mr Fox', 2009, 10, 7.9)
;

################# OLD MOVIES SEED
INSERT INTO 
    movies (title, release_year, director_id, rating)
VALUES
    ('The Shawshank Redemption', 1994, 1, 9.3),
    ('The Green Mile', 1999, 1, 8.6),
    ('The Mist', 2007, 1, 7.1),
    ('The Godfather', 1972, 5, 9.2),
    ('The Godfather Part II', 1974, 5, 9.0),
    ('Apocalypse Now', 1979, 5, 8.4),
    ('The Dark Knight', 2008, 6, 9.0),
    ('Inception', 2010, 6, 8.8),
    ('Interstellar', 2014, 6, 8.7),
    ('Dunkirk', 2017, 6, 7.8),
    ('Pulp Fiction', 1994, 7, 8.9),
    ('Kill Bill: Volume 1', 2003, 7, 8.2),
    ('The Prestige', 2006, 6, 8.5),
    ('Memento', 2000, 6, 8.4),
    ('Insomnia', 2002, 6, 7.2)
;

