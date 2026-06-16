import frappe

def execute(filters=None):
    data = frappe.db.sql("""
        SELECT
            c.name AS course,
            c.course_title,
            COUNT(e.name) AS enrolled_students
        FROM `tabCourse` c
        LEFT JOIN `tabStudent Enrollment` e
            ON e.course = c.name
        GROUP BY c.name
        ORDER BY enrolled_students DESC
    """, as_dict=True)

    columns = [
        {
            "label": "Course",
            "fieldname": "course",
            "fieldtype": "Link",
            "options": "Course",
            "width": 200
        },
        {
            "label": "Course Title",
            "fieldname": "course_title",
            "fieldtype": "Data",
            "width": 200
        },
        {
            "label": "Enrolled Students",
            "fieldname": "enrolled_students",
            "fieldtype": "Int",
            "width": 180
        }
    ]

    return columns, data