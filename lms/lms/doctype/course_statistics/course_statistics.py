import frappe
from frappe import _
from frappe.model.document import Document


class CourseStatistics(Document):
    def before_save(self):
        frappe.throw(
            _("Course Statistics is a read-only viewer and cannot be saved.")
        )


@frappe.whitelist()
def get_course_statistics(course):
    if not course:
        return {}

    max_student = frappe.db.get_value(
        "Course",
        course,
        "max_student"
    ) or 0

    enrolled_students = frappe.db.count(
        "Student Enrollment",
        {
            "course": course
        }
    )

    remaining_seats = max_student - enrolled_students

    course_doc = frappe.get_doc("Course", course)

    number_of_lessons = len(course_doc.lessons or [])

    duration = 0

    for lesson in course_doc.lessons:
        duration += lesson.duration or 0

    return {
        "max_student": max_student,
        "enrolled_students": enrolled_students,
        "remaining_seats": remaining_seats,
        "number_of_lessons": number_of_lessons,
        "duration": duration,
    }