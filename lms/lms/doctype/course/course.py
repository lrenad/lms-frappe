import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import cint


class Course(Document):

    def validate(self):
        self.validate_max_student()
        self.set_default_lesson_duration()

    def validate_max_student(self):
        if cint(self.max_student) <= 0:
            frappe.throw(
                _("Maximum Students must be greater than zero.")
            )

    def set_default_lesson_duration(self):
        default_duration = frappe.db.get_single_value(
            "LMS Settings",
            "default_course_duration"
        )

        for lesson in self.lessons:
            if not lesson.duration:
                lesson.duration = default_duration

@frappe.whitelist()
def enroll_student(course, student):
    enrollment = frappe.get_doc({
        "doctype": "Student Enrollment",
        "course": course,
        "student": student
    })

    enrollment.insert()

    return True