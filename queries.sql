-- Q1: Which devices need repair?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair'
ORDER BY device_id;

-- Q2: How many devices are in each status?
SELECT status, COUNT(*) AS total
FROM devices
GROUP BY status
ORDER BY total DESC, status;

-- Q3: Which spare devices can we lend out?
SELECT device_id, device_type, assigned_to AS location
FROM devices
WHERE status = 'Spare';
