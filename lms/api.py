import frappe
from frappe import _


@frappe.whitelist()
def get_course_details(course):
    try:
        doc = frappe.get_doc("Course", course)

        return {
            "success": True,
            "data": {
                "name": doc.name,
                "course_title": doc.course_title,
                "status": doc.status,
                "maximum_students": doc.maximum_students,
            }
        }

    except Exception as e:
        return {
            "success": False,
            "message": str(e)
        }


@frappe.whitelist()
def get_course_statistics(course):

    maximum_students = frappe.db.get_value(
        "Course",
        course,
        "maximum_students"
    ) or 0

    enrolled_students = frappe.db.count(
        "Student Enrollment",
        {"course": course}
    )

    return {
        "success": True,
        "data": {
            "maximum_students": maximum_students,
            "enrolled_students": enrolled_students,
            "remaining_seats": maximum_students - enrolled_students
        }
    }


@frappe.whitelist()
def get_available_seats(course):

    maximum_student = frappe.db.get_value(
        "Course",
        course,
        "maximum_student"
    ) or 0

    enrolled_students = frappe.db.count(
        "Student Enrollment",
        {"course": course}
    )

    return {
        "success": True,
        "data": {
            "available_seats": maximum_student - enrolled_students
        }
    }