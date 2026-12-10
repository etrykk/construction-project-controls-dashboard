-- Synthetic records copied from the HTML prototype. Cash amounts are whole US dollars.

INSERT INTO projects (id, name, sector) VALUES
    (1, 'Westfield Medical Pavilion', 'Healthcare'),
    (2, 'Northline Distribution Center', 'Industrial'),
    (3, 'Riverside Technical Campus', 'Education'),
    (4, 'Hawthorne Process Expansion', 'Manufacturing');

INSERT INTO monthly_metrics (project_id, month, schedule_pct, cost_variance_pct, incidents, open_rfis,
                             forecast_usd, actual_usd, completed, in_progress, planned) VALUES
    (1, '2026-06', 88, 1.2, 0, 6, 720000, 690000, 26, 24, 38),
    (1, '2026-07', 91, 1.6, 0, 7, 860000, 820000, 30, 24, 34),
    (1, '2026-08', 93, 2.2, 0, 8, 1100000, 1085000, 34, 24, 30),
    (1, '2026-09', 89, 2.4, 0, 9, 1200000, 1230000, 38, 24, 26),
    (1, '2026-10', 88, 3.1, 0, 11, 1280000, 1370000, 42, 24, 22),
    (1, '2026-11', 91, 3.4, 0, 12, 1420000, 1510000, 46, 24, 18),
    (2, '2026-06', 89, 0.8, 0, 7, 510000, 500000, 32, 20, 35),
    (2, '2026-07', 92, 0.6, 0, 6, 690000, 710000, 36, 20, 31),
    (2, '2026-08', 93, 0.4, 0, 5, 820000, 790000, 40, 20, 27),
    (2, '2026-09', 96, 0.6, 0, 5, 950000, 910000, 44, 20, 23),
    (2, '2026-10', 97, 0.5, 0, 4, 1080000, 1060000, 48, 20, 19),
    (2, '2026-11', 98, 0.4, 0, 4, 1240000, 1190000, 52, 20, 15),
    (3, '2026-06', 94, 0.2, 0, 6, 350000, 320000, 43, 29, 36),
    (3, '2026-07', 93, 0.5, 0, 5, 440000, 430000, 47, 29, 32),
    (3, '2026-08', 95, 0.1, 0, 5, 610000, 595000, 51, 29, 28),
    (3, '2026-09', 96, -0.2, 0, 4, 740000, 730000, 55, 29, 24),
    (3, '2026-10', 98, -0.3, 0, 4, 890000, 875000, 59, 29, 20),
    (3, '2026-11', 99, -0.6, 0, 3, 1020000, 1010000, 63, 29, 16),
    (4, '2026-06', 91, 1.3, 0, 8, 470000, 450000, 15, 19, 34),
    (4, '2026-07', 93, 1.7, 0, 7, 590000, 610000, 19, 19, 30),
    (4, '2026-08', 96, 1.8, 0, 7, 730000, 755000, 23, 19, 26),
    (4, '2026-09', 96, 1.8, 1, 7, 880000, 900000, 27, 19, 22),
    (4, '2026-10', 95, 1.7, 0, 8, 970000, 960000, 31, 19, 18),
    (4, '2026-11', 96, 1.5, 0, 7, 1150000, 1130000, 35, 19, 14);

INSERT INTO risks (project_id, name, severity, likelihood, opened_month, closed_month, mitigation) VALUES
    (1, 'Air handler delivery', 'High', 'Likely', '2026-07', NULL, 'Confirm a backup supplier and track fabrication weekly.'),
    (1, 'Utility tie-in window', 'Medium', 'Possible', '2026-08', NULL, 'Reserve an alternate outage window.'),
    (1, 'Permit review delay', 'Low', 'Possible', '2026-06', '2026-09', 'Confirm approval and release the hold.'),
    (2, 'Loading dock equipment delay', 'Medium', 'Possible', '2026-09', NULL, 'Verify lead times before releasing the order.'),
    (2, 'Stormwater inspection', 'Low', 'Unlikely', '2026-08', '2026-11', 'Complete the inspection and record sign-off.'),
    (3, 'Classroom equipment changes', 'Medium', 'Possible', '2026-10', NULL, 'Agree on equipment requirements before procurement.'),
    (3, 'Design coordination conflict', 'Low', 'Unlikely', '2026-07', '2026-08', 'Verify the coordinated model with trade leads.'),
    (4, 'Shutdown window conflict', 'High', 'Likely', '2026-08', NULL, 'Confirm the shutdown date with plant operations.'),
    (4, 'Controls commissioning delay', 'Medium', 'Possible', '2026-11', NULL, 'Book the vendor and verify readiness weekly.');
