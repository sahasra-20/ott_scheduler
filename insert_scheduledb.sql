'insert into genre(genre_id,genre_name) VALUES
(1,'Thriller'),
(2,'Comedy'),
(3,'Action/Drama'),
(4,'Horror');

insert into showtype(showtype_id,showtype_name) VALUES
(1,'Series'),
(2,'Movie'),
(3,'Anyothertype');

insert into users(user_id,user_name) VALUES
(1, 'John'),
(2, 'Emma'),
(3, 'Ali'),
(4, 'Lily'),
(5, 'Raj'),
(6, 'Maya'),
(7, 'Tom'),
(8, 'Sophia'),
(9, 'Sam'),
(10, 'Anna'),
(11, 'Ben'),
(12, 'Nina'),
(13, 'Max'),
(14, 'Sara'),
(15, 'Luke');

insert into shows(show_id,show_name,genrefk,showtypefk) VALUES 
(1,'stranger things',1,2),
(2, 'The Office', 2, 2),
(3, 'Interstellar', 3, 1),
(4, 'The Conjuring', 4, 1),
(5, 'Friends', 2, 2),
(6, 'Deadpool', 3, 1),
(7, '3 Idiots', 3, 1),
(8, 'Baahubali', 3, 1),
(9, 'Spider-Man: No Way Home', 3, 1),
(10, 'Squid-game',1,2);


insert into user_show(user_show_id, userfk, showfk, watched_at, watched_on) VALUES
(1, 1, 1, '08:15:00', 'Saturday'),
(2, 1, 2, '22:00:00', 'Friday'),
(3, 1, 6, '23:30:00', 'Sunday'),
(4, 2, 1, '10:00:00', 'Saturday'),
(5, 2, 10, '22:30:00', 'Friday'),
(6, 3, 7, '13:00:00', 'Wednesday'),
(7, 3, 1, '22:30:00', 'Sunday'),
(8, 4, 4, '19:00:00', 'Friday'),
(9, 5, 3, '14:00:00', 'Saturday'),
(10, 6, 9, '22:00:00', 'Saturday'),
(11, 7, 1, '08:30:00', 'Sunday'),
(12, 8, 5, '20:00:00', 'Monday'),
(13, 8, 10, '15:00:00', 'Saturday'),
(14, 9, 8, '23:00:00', 'Friday'),
(15, 10, 6, '10:00:00', 'Wednesday'),
(16, 11, 3, '13:30:00', 'Sunday'),
(17, 12, 9, '20:00:00', 'Saturday'),
(18, 14, 4, '22:30:00', 'Friday');

insert into release_schedule(release_schedule_id, release_day, release_time, release_freq, showfk) VALUES
(1, 'Saturday', '10:00:00', 'One-time', 1),
(2, 'Friday', '22:00:00', 'One-time', 2),
(3, 'Saturday', '20:00:00', 'Weekly', 3),
(4, 'Sunday', '09:00:00', 'One-time', 4),
(5, 'Saturday', '14:00:00', 'One-time', 5),
(6, 'Monday', '18:00:00', 'One-time', 6),
(7, 'Saturday', '08:30:00', 'Weekly', 7),
(8, 'Wednesday', '12:00:00', '10-days Once', 8),
(9, 'Saturday', '20:00:00', 'Weekly', 9),
(10, 'Friday', '10:00:00', 'Weekly', 10);



