-- liczba ofert

SELECT COUNT(*) AS total_jobs
FROM jobs;

-- średnie wynagrodzenie

SELECT ROUND(AVG(avg_salary),2)
FROM jobs;

-- liczba ofert na stanowisko

SELECT
    title,
    COUNT(*)
FROM jobs
GROUP BY title
ORDER BY COUNT(*) DESC;