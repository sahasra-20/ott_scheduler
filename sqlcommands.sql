select *
from user_show;

select user_name,show_name
from users,shows,user_show
where user_id=userfk;



SELECT shows.show_name, COUNT(DISTINCT user_show.userfk)
FROM user_show
JOIN shows ON user_show.showfk = shows.show_id
GROUP BY shows.show_name
HAVING COUNT(DISTINCT user_show.userfk) > 1
ORDER BY COUNT(DISTINCT user_show.userfk) DESC;



SELECT s.show_name, COUNT(us.userfk) AS watch_count
FROM shows s
LEFT JOIN user_show us ON s.show_id = us.showfk
GROUP BY s.show_id, s.show_name
ORDER BY watch_count ASC;



/*--Functionality: See which shows are watched most often.
--This gives a ranked list of shows based on watch count.
*/
SELECT s.show_name, COUNT(us.userfk) AS total_views
FROM shows s
JOIN user_show us ON s.show_id = us.showfk
GROUP BY s.show_id, s.show_name
ORDER BY total_views DESC;



/*--Step 1: Retrieve least-watched shows*/

SELECT s.show_id, s.show_name, COUNT(us.userfk) AS view_count
FROM shows s
LEFT JOIN user_show us ON s.show_id = us.showfk
GROUP BY s.show_id, s.show_name
ORDER BY view_count ASC;




/*
 --This gives a full listing of all shows with genre, type, and release info.
 */
SELECT s.show_name, g.genre_name, st.showtype_name, rs.release_day, rs.release_time, rs.release_freq
FROM shows s
JOIN genre g ON s.genrefk = g.genre_id
JOIN showtype st ON s.showtypefk = st.showtype_id
LEFT JOIN release_schedule rs ON s.show_id = rs.showfk;

