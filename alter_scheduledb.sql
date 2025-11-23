alter table shows
	add constraint fk_show1 FOREIGN KEY (genrefk) REFERENCES genre(genre_id),
	add constraint fk_show2 FOREIGN KEY (showtypefk) REFERENCES showtype(showtype_id);
	
	
alter table user_show
	add constraint fk_user_show1 FOREIGN KEY (userfk) REFERENCES users(user_id),
	add constraint fk_user_show2 FOREIGN KEY (showfk) REFERENCES shows(show_id);
	
	
alter table release_schedule
	add constraint fk_release_schedule FOREIGN KEY (showfk) REFERENCES shows(show_id);
	
