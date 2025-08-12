   DROP TABLE IF EXISTS claveentidad;
   CREATE TABLE claveentidad (
      entidad    char(40) NOT NULL,
      atributo    char(35) NOT NULL,
      clave     int NOT NULL ,
      primary key (entidad,atributo));


DROP TABLE IF EXISTS demand;
CREATE TABLE demand (
   dayoftheweek integer NOT NULL ,
   shift integer NOT NULL ,
   at timestamp NOT NULL ,
   floor integer NOT NULL ,
   userupd varchar(50) default 'ADMIN',
   dateupd timestamp default CURRENT_TIMESTAMP,
   primary key (dayoftheweek,shift,at)
);

DROP TABLE IF EXISTS standby;
CREATE TABLE standby (
   dayoftheweek integer NULL ,
   shift integer NULL ,
   at timestamp NULL ,
   to timestamp NULL ,
   seconds integer NULL ,
   floor integer NULL ,
   userupd varchar(50) default 'ADMIN',
   dateupd timestamp default CURRENT_TIMESTAMP,
   primary key (dayoftheweek,shift,at)
);
