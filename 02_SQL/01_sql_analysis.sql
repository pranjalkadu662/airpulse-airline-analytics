USE airpulse_db;

SELECT
    COUNT(*) AS total_rows,
    COUNT(reporting_airline) AS airline_records,
    COUNT(depdelay) AS delay_records,
    COUNT(cancelled) AS cancellation_records
FROM flights;

SELECT cancelled, COUNT(*) AS total
FROM flights
GROUP BY cancelled;

SELECT reporting_airline, COUNT(*) AS total_flights
FROM flights
GROUP BY reporting_airline
ORDER BY total_flights DESC
LIMIT 10;
