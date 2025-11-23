create table shows(

	show_id int,
	genrefk int,
	showtypefk int,
	show_name varchar(30) NOT NULL,
	constraint pk_show PRIMARY KEY (show_id)
);
create table genre(

	genre_id int,
	genre_name varchar(30) NOT NULL,
	constraint pk_genre PRIMARY KEY (genre_id)
);
create table showtype(

	showtype_id int,
	showtype_name varchar(30) NOT NULL,
	constraint pk_showtype PRIMARY KEY (showtype_id)
);
create table users(

	user_id int,
	user_name varchar(30) ,
	constraint pk_user PRIMARY KEY (user_id)
);
create table user_show(

	user_show_id int,
	userfk int,
	showfk int,
	watched_at varchar(8),
	watched_on varchar(30),
	constraint pk_user_show PRIMARY KEY (user_show_id)
);
create table release_schedule(

	release_schedule_id int,
	release_day varchar(30) ,
	release_time varchar(8),
	release_freq varchar(30),
	showfk int,
	constraint pk_release_schedule PRIMARY KEY (release_schedule_id)
);

	
	
