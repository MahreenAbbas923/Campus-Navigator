# Simple campus map as dictionary (like Romania map)
campus_map = {
    'Library': [('IT Department', 200), ('Administration Office', 300), ('Auditorium', 150), ('Botanical Garden', 180), ('Student Center', 170)],
    'IT Department': [('Library', 200), ('Cafeteria', 150), ('Administration Office', 200), ('Parking Lot', 100), ('Science Lab', 120), ('Engineering Block', 180)],
    'Cafeteria': [('IT Department', 150), ('Sports Complex', 300), ('Hostel', 250), ('Medical Center', 180), ('Science Lab', 90)],
    'Administration Office': [('Library', 300), ('IT Department', 200), ('Hostel', 400), ('Parking Lot', 120), ('Botanical Garden', 220), ('Finance Office', 80)],
    'Hostel': [('Administration Office', 400), ('Cafeteria', 250), ('Sports Complex', 350), ('Medical Center', 220), ('Botanical Garden', 280)],
    'Auditorium': [('Library', 150), ('Medical Center', 170), ('Botanical Garden', 130), ('Student Center', 160)],
    'Medical Center': [('Auditorium', 170), ('Cafeteria', 180), ('Hostel', 220), ('Sports Complex', 280), ('Science Lab', 160)],
    'Sports Complex': [('Cafeteria', 300), ('Hostel', 350), ('Medical Center', 280), ('Parking Lot', 320), ('Gymnasium', 150)],
    'Science Lab': [('IT Department', 120), ('Cafeteria', 90), ('Medical Center', 160), ('Botanical Garden', 140), ('Research Center', 160)],
    'Parking Lot': [('IT Department', 100), ('Administration Office', 120), ('Sports Complex', 320), ('Auditorium', 90), ('Medical Center', 200), ('Science Lab', 110)],
    'Botanical Garden': [('Library', 180), ('Administration Office', 220), ('Hostel', 280), ('Auditorium', 130), ('Science Lab', 140)],

    'Engineering Block': [('IT Department', 180), ('Research Center', 140)],
    'Finance Office': [('Administration Office', 80)],
    'Gymnasium': [('Sports Complex', 150)],
    'Research Center': [('Science Lab', 160), ('Engineering Block', 140)],
    'Student Center': [('Library', 170), ('Auditorium', 160)]
}