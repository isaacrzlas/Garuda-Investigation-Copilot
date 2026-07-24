INSERT INTO crime_cases (
    fir_number,
    title,
    summary,
    crime_type,
    status,
    district,
    police_station,
    investigating_officer,
    incident_date,
    latitude,
    longitude,
    acts_sections,
    modus_operandi
) VALUES
(
    'MYS-ROB-2026-001',
    'Chain snatching near Devaraja Market',
    'Victim reported two unidentified persons on a motorcycle snatching a gold chain near Devaraja Market during evening hours.',
    'Robbery',
    'Active',
    'Mysuru',
    'Devaraja Police Station',
    'Inspector Kavitha Rao',
    '2026-01-18',
    12.305200,
    76.655200,
    'IPC 392',
    'Two-wheeler approach, evening crowd cover, rapid escape through market lanes'
),
(
    'MYS-ROB-2026-014',
    'Repeat motorcycle robbery pattern in Nazarbad',
    'A similar motorcycle-assisted robbery was recorded with a matching escape pattern and shared mobile number surfaced during witness calls.',
    'Robbery',
    'Active',
    'Mysuru',
    'Nazarbad Police Station',
    'PSI Manjunath Hegde',
    '2026-02-07',
    12.298900,
    76.665900,
    'IPC 392, IPC 34',
    'Two-wheeler approach, target selection near commercial area, shared mobile contact in witness records'
),
(
    'BLR-BUR-2026-021',
    'Residential burglary in Jayanagar',
    'Locked residence was entered during daytime hours. CCTV indicates one person surveying the street before entry.',
    'Burglary',
    'Under Review',
    'Bengaluru',
    'Jayanagar Police Station',
    'Inspector Asha Nair',
    '2026-03-11',
    12.925000,
    77.593800,
    'IPC 454, IPC 380',
    'Daytime locked-house entry, prior surveillance, low-noise exit'
),
(
    'DWR-CYB-2026-006',
    'UPI fraud targeting senior citizen',
    'Complainant transferred funds after receiving a fraudulent bank verification call. The receiving account is linked to another complaint.',
    'Cyber Fraud',
    'Active',
    'Dharwad',
    'Dharwad Cyber Crime Police Station',
    'Inspector Ramesh Patil',
    '2026-04-04',
    15.458900,
    75.007800,
    'IT Act 66D, IPC 420',
    'Impersonation call, UPI collect request, layered wallet transfer'
),
(
    'MLR-NAR-2026-003',
    'Narcotics seizure near transport hub',
    'Patrol team seized narcotic substances from two suspects near a bus terminal. One suspect appears in a prior possession case.',
    'Narcotics',
    'Closed',
    'Mangaluru',
    'Mangaluru North Police Station',
    'Inspector Farhan Ali',
    '2026-02-22',
    12.870300,
    74.842800,
    'NDPS Act 20(b)',
    'Transport hub handoff, small packets, repeat possession history'
);

INSERT INTO case_entities (case_id, entity_type, role, name, identifier, details) VALUES
(1, 'Person', 'Victim', 'Anitha S', 'VICT-MYS-001', 'Reported chain snatching near Devaraja Market.'),
(1, 'Vehicle', 'Suspect Vehicle', 'Black motorcycle', 'KA-09-PARTIAL-44', 'Partial registration from witness statement.'),
(2, 'Person', 'Accused', 'Ravi K', 'ACC-MYS-118', 'Appears in multiple robbery-related records.'),
(2, 'Mobile Number', 'Shared Contact', '+91-90000-01414', 'MOB-MYS-01414', 'Number surfaced in witness contact records.'),
(3, 'Person', 'Accused', 'Unknown male suspect', 'ACC-BLR-UNKNOWN-021', 'Captured in CCTV footage before entry.'),
(4, 'Financial Account', 'Receiving Account', 'Account ending 5521', 'FIN-DWR-5521', 'Linked to another cyber fraud complaint.'),
(5, 'Person', 'Accused', 'Sameer P', 'ACC-MLR-045', 'Prior possession case recorded in district records.');

-- Default demo users are also bootstrapped by the backend if this table is empty.
-- Password for both users: garuda
INSERT INTO users (email, full_name, role, password_hash, is_active) VALUES
('admin@garuda.local', 'Garuda Super Administrator', 'Super Administrator', 'pbkdf2_sha256$demo-admin$jUaFQOb9oZ97MRgpP_moneAKJaEo8MQNNWhNhLBpUyw=', TRUE),
('investigator@garuda.local', 'Demo Investigating Officer', 'Investigating Officer', 'pbkdf2_sha256$demo-investigator$wsMZsE8cTs533fG2gXMI6Qst2ECZxZYZTkqDuclc41w=', TRUE)
ON CONFLICT (email) DO NOTHING;
