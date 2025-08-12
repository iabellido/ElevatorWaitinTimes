DROP FUNCTION IF EXISTS fn_demandIns;
CREATE OR REPLACE FUNCTION fn_demandIns(vdayoftheweek integer,vshift integer,vat timestamp,vfloor integer, vuserupd varchar(50) default 'ADMIN')
RETURNS INTEGER AS $$
DECLARE lastid INTEGER;
BEGIN
  INSERT INTO demand(dayoftheweek,shift,at,floor,userupd)
  VALUES(vdayoftheweek,vshift,vat,vfloor, vuserupd)
  ;
  RETURN 0;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_demandUpd;
CREATE OR REPLACE FUNCTION fn_demandUpd(vdayoftheweek integer,vshift integer,vat timestamp,vfloor integer, vuserupd varchar(50) default 'ADMIN')
RETURNS INTEGER AS $$
DECLARE     vvdayoftheweek INTEGER;
    vvshift INTEGER;
    vvat TIMESTAMP;
    vvfloor INTEGER;

    lastid INTEGER;
BEGIN
  SELECT 
  dayoftheweek,shift,at,floor INTO vvdayoftheweek,vvshift,vvat,vvfloor
  FROM demand
  WHERE  dayoftheweek = vdayoftheweek and shift = vshift and at = vat;
  IF vdayoftheweek <> -1 THEN
    SET vvdayoftheweek = vdayoftheweek;
  END IF;
  IF vshift <> -1 THEN
    SET vvshift = vshift;
  END IF;
  IF vat <> '1900-01-01' THEN
    SET vvat = vat;
  END IF;
  IF vfloor <> -1 THEN
    SET vvfloor = vfloor;
  END IF;

  UPDATE demand
  SET 
  floor = vvfloor
  ,userupd = vuserupd
  WHERE  dayoftheweek = vdayoftheweek and shift = vshift and at = vat;
  GET DIAGNOSTICS lastid = ROW_COUNT;
  RETURN lastid;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_demandDel;
CREATE OR REPLACE FUNCTION fn_demandDel(vdayoftheweek integer,vshift integer,vat timestamp)
RETURNS INTEGER AS $$
DECLARE lastid INTEGER;
BEGIN
  DELETE FROM demand
  WHERE  dayoftheweek = vdayoftheweek and shift = vshift and at = vat;
  GET DIAGNOSTICS lastid = ROW_COUNT;
  RETURN lastid;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_demandDelPK;
CREATE OR REPLACE FUNCTION fn_demandDelPK(vdayoftheweek integer,vshift integer,vat timestamp)
RETURNS INTEGER AS $$
DECLARE lastid INTEGER;
BEGIN
  DELETE FROM demand
  WHERE  ((dayoftheweek = vdayoftheweek) or (vdayoftheweek=-1)) and ((shift = vshift) or (vshift=-1)) and ((at = vat) or (vat='1900-01-01'));
  GET DIAGNOSTICS lastid = ROW_COUNT;
  RETURN lastid;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_demandPK;
CREATE OR REPLACE FUNCTION fn_demandPK(vdayoftheweek integer,vshift integer,vat timestamp)
RETURNS TABLE(dayoftheweek integer,shift integer,at timestamp,floor integer)
AS $$
BEGIN
  RETURN QUERY
  SELECT a.dayoftheweek,a.shift,a.at,a.floor
  FROM demand a
  WHERE  ((a.dayoftheweek = vdayoftheweek) or (vdayoftheweek=-1)) and ((a.shift = vshift) or (vshift=-1)) and ((a.at = vat) or (vat='1900-01-01'));
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_demandNOPK;
CREATE OR REPLACE FUNCTION fn_demandNOPK(vfloor integer)
RETURNS TABLE(dayoftheweek integer,shift integer,at timestamp,floor integer)
AS $$
BEGIN
  RETURN QUERY
  SELECT a.dayoftheweek,a.shift,a.at,a.floor
  FROM demand a
  WHERE  ((a.floor = vfloor) or (vfloor=-1))
  ;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_demandT;
CREATE OR REPLACE FUNCTION fn_demandT(vdayoftheweek integer,vshift integer,vat timestamp,vfloor integer)
RETURNS TABLE(dayoftheweek integer,shift integer,at timestamp,floor integer)
AS $$
BEGIN
  RETURN QUERY
  SELECT a.dayoftheweek,a.shift,a.at,a.floor
  FROM demand a
  WHERE  ((a.dayoftheweek = vdayoftheweek) or (vdayoftheweek=-1)) and ((a.shift = vshift) or (vshift=-1)) and ((a.at = vat) or (vat='1900-01-01')) and ((a.floor = vfloor) or (vfloor=-1))
  ;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_demandSF;
CREATE OR REPLACE FUNCTION fn_demandSF()
RETURNS TABLE(dayoftheweek integer,shift integer,at timestamp,floor integer)
AS $$
BEGIN
  RETURN QUERY
  SELECT a.dayoftheweek,a.shift,a.at,a.floor
  FROM demand a;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_demandExist;
CREATE OR REPLACE FUNCTION fn_demandExist(vdayoftheweek integer,vshift integer,vat timestamp)
RETURNS INTEGER AS $$
BEGIN
 RETURN (
  SELECT count(*) AS cantidad
  FROM demand
  WHERE  ((dayoftheweek = vdayoftheweek) or (vdayoftheweek=-1)) and ((shift = vshift) or (vshift=-1)) and ((at = vat) or (vat='1900-01-01'))
 );
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_demandExistT;
CREATE OR REPLACE FUNCTION fn_demandExistT(vdayoftheweek integer,vshift integer,vat timestamp,vfloor integer)
RETURNS INTEGER AS $$
BEGIN
 RETURN (
  SELECT count(*) AS cantidad
  FROM demand
  WHERE  ((dayoftheweek = vdayoftheweek) or (vdayoftheweek=-1)) and ((shift = vshift) or (vshift=-1)) and ((at = vat) or (vat='1900-01-01')) and ((floor = vfloor) or (vfloor=-1))
 );
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_standbyIns;
CREATE OR REPLACE FUNCTION fn_standbyIns(vdayoftheweek integer,vshift integer,vat timestamp,vto timestamp,vseconds integer,vfloor integer, vuserupd varchar(50) default 'ADMIN')
RETURNS INTEGER AS $$
DECLARE lastid INTEGER;
BEGIN
  INSERT INTO standby(dayoftheweek,shift,at,to,seconds,floor,userupd)
  VALUES(vdayoftheweek,vshift,vat,vto,vseconds,vfloor, vuserupd)
  ;
  RETURN 0;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_standbyUpd;
CREATE OR REPLACE FUNCTION fn_standbyUpd(vdayoftheweek integer,vshift integer,vat timestamp,vto timestamp,vseconds integer,vfloor integer, vuserupd varchar(50) default 'ADMIN')
RETURNS INTEGER AS $$
DECLARE     vvdayoftheweek INTEGER;
    vvshift INTEGER;
    vvat TIMESTAMP;
    vvto TIMESTAMP;
    vvseconds INTEGER;
    vvfloor INTEGER;

    lastid INTEGER;
BEGIN
  SELECT 
  dayoftheweek,shift,at,to,seconds,floor INTO vvdayoftheweek,vvshift,vvat,vvto,vvseconds,vvfloor
  FROM standby
  WHERE  dayoftheweek = vdayoftheweek and shift = vshift and at = vat;
  IF vdayoftheweek <> -1 THEN
    SET vvdayoftheweek = vdayoftheweek;
  END IF;
  IF vshift <> -1 THEN
    SET vvshift = vshift;
  END IF;
  IF vat <> '1900-01-01' THEN
    SET vvat = vat;
  END IF;
  IF vto <> '1900-01-01' THEN
    SET vvto = vto;
  END IF;
  IF vseconds <> -1 THEN
    SET vvseconds = vseconds;
  END IF;
  IF vfloor <> -1 THEN
    SET vvfloor = vfloor;
  END IF;

  UPDATE standby
  SET 
  to = vvto,
  seconds = vvseconds,
  floor = vvfloor
  ,userupd = vuserupd
  WHERE  dayoftheweek = vdayoftheweek and shift = vshift and at = vat;
  GET DIAGNOSTICS lastid = ROW_COUNT;
  RETURN lastid;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_standbyDel;
CREATE OR REPLACE FUNCTION fn_standbyDel(vdayoftheweek integer,vshift integer,vat timestamp)
RETURNS INTEGER AS $$
DECLARE lastid INTEGER;
BEGIN
  DELETE FROM standby
  WHERE  dayoftheweek = vdayoftheweek and shift = vshift and at = vat;
  GET DIAGNOSTICS lastid = ROW_COUNT;
  RETURN lastid;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_standbyDelPK;
CREATE OR REPLACE FUNCTION fn_standbyDelPK(vdayoftheweek integer,vshift integer,vat timestamp)
RETURNS INTEGER AS $$
DECLARE lastid INTEGER;
BEGIN
  DELETE FROM standby
  WHERE  ((dayoftheweek = vdayoftheweek) or (vdayoftheweek=-1)) and ((shift = vshift) or (vshift=-1)) and ((at = vat) or (vat='1900-01-01'));
  GET DIAGNOSTICS lastid = ROW_COUNT;
  RETURN lastid;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_standbyPK;
CREATE OR REPLACE FUNCTION fn_standbyPK(vdayoftheweek integer,vshift integer,vat timestamp)
RETURNS TABLE(dayoftheweek integer,shift integer,at timestamp,to timestamp,seconds integer,floor integer)
AS $$
BEGIN
  RETURN QUERY
  SELECT a.dayoftheweek,a.shift,a.at,a.to,a.seconds,a.floor
  FROM standby a
  WHERE  ((a.dayoftheweek = vdayoftheweek) or (vdayoftheweek=-1)) and ((a.shift = vshift) or (vshift=-1)) and ((a.at = vat) or (vat='1900-01-01'));
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_standbyNOPK;
CREATE OR REPLACE FUNCTION fn_standbyNOPK(vto timestamp,vseconds integer,vfloor integer)
RETURNS TABLE(dayoftheweek integer,shift integer,at timestamp,to timestamp,seconds integer,floor integer)
AS $$
BEGIN
  RETURN QUERY
  SELECT a.dayoftheweek,a.shift,a.at,a.to,a.seconds,a.floor
  FROM standby a
  WHERE  ((a.to = vto) or (vto='1900-01-01')) and ((a.seconds = vseconds) or (vseconds=-1)) and ((a.floor = vfloor) or (vfloor=-1))
  ;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_standbyT;
CREATE OR REPLACE FUNCTION fn_standbyT(vdayoftheweek integer,vshift integer,vat timestamp,vto timestamp,vseconds integer,vfloor integer)
RETURNS TABLE(dayoftheweek integer,shift integer,at timestamp,to timestamp,seconds integer,floor integer)
AS $$
BEGIN
  RETURN QUERY
  SELECT a.dayoftheweek,a.shift,a.at,a.to,a.seconds,a.floor
  FROM standby a
  WHERE  ((a.dayoftheweek = vdayoftheweek) or (vdayoftheweek=-1)) and ((a.shift = vshift) or (vshift=-1)) and ((a.at = vat) or (vat='1900-01-01')) and ((a.to = vto) or (vto='1900-01-01')) and ((a.seconds = vseconds) or (vseconds=-1)) and ((a.floor = vfloor) or (vfloor=-1))
  ;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_standbySF;
CREATE OR REPLACE FUNCTION fn_standbySF()
RETURNS TABLE(dayoftheweek integer,shift integer,at timestamp,to timestamp,seconds integer,floor integer)
AS $$
BEGIN
  RETURN QUERY
  SELECT a.dayoftheweek,a.shift,a.at,a.to,a.seconds,a.floor
  FROM standby a;
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_standbyExist;
CREATE OR REPLACE FUNCTION fn_standbyExist(vdayoftheweek integer,vshift integer,vat timestamp)
RETURNS INTEGER AS $$
BEGIN
 RETURN (
  SELECT count(*) AS cantidad
  FROM standby
  WHERE  ((dayoftheweek = vdayoftheweek) or (vdayoftheweek=-1)) and ((shift = vshift) or (vshift=-1)) and ((at = vat) or (vat='1900-01-01'))
 );
END;
$$ LANGUAGE plpgsql;

DROP FUNCTION IF EXISTS fn_standbyExistT;
CREATE OR REPLACE FUNCTION fn_standbyExistT(vdayoftheweek integer,vshift integer,vat timestamp,vto timestamp,vseconds integer,vfloor integer)
RETURNS INTEGER AS $$
BEGIN
 RETURN (
  SELECT count(*) AS cantidad
  FROM standby
  WHERE  ((dayoftheweek = vdayoftheweek) or (vdayoftheweek=-1)) and ((shift = vshift) or (vshift=-1)) and ((at = vat) or (vat='1900-01-01')) and ((to = vto) or (vto='1900-01-01')) and ((seconds = vseconds) or (vseconds=-1)) and ((floor = vfloor) or (vfloor=-1))
 );
END;
$$ LANGUAGE plpgsql;


DROP FUNCTION IF EXISTS fn_obtieneClaveDeEntidad;
CREATE OR REPLACE FUNCTION fn_obtieneClaveDeEntidad(ventidad varchar(40),vatributo varchar(35))
RETURNS integer AS $$
BEGIN
  UPDATE claveentidad
  SET clave = clave +1
  WHERE entidad=ventidad
  AND   atributo=vatributo;

  SELECT MAX(clave) as clave
  FROM claveentidad
  WHERE entidad=ventidad
  AND atributo=vatributo;
END;
$$ LANGUAGE plpgsql;
