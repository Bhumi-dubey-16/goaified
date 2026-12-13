-- Makes a login that can only READ the employee tables.
-- The password is passed in as the psql variable pw (see the README), so it is not stored here.
CREATE ROLE helper_reader LOGIN PASSWORD :'pw';
GRANT CONNECT ON DATABASE goaified TO helper_reader;
GRANT USAGE ON SCHEMA public TO helper_reader;
GRANT SELECT ON employees, leave_balances, tickets TO helper_reader;
