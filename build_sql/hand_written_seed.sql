
INSERT INTO enrichment_statuses (enrichment_status_id, enrichment_status) VALUES
    (1, 'pending'), (2, 'completed'), (3, 'not_found'), (4, 'failed');


INSERT INTO user_roles (role_id, role) VALUES (1, 'ADMIN'), (2, 'USER');

INSERT INTO users(user_id, username, password_hash, role_id) VALUES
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