import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import nowdate


class StudentEnrollment(Document):

    def before_insert(self):
        # Automatically set enrollment date
        self.enrollment_date = nowdate()

    def validate(self):
        self.validate_course_capacity()
        self.validate_self_enrollment()

    def validate_course_capacity(self):
        max_students = frappe.db.get_value(
            "Course",
            self.course,
            "max_student"
        )

        if not max_students:
            return

        current_enrollments = frappe.db.count(
            "Student Enrollment",
            {
                "course": self.course
            }
        )

        if current_enrollments >= max_students:
            frappe.throw(
                _("This course has reached its maximum student capacity.")
            )

    def validate_self_enrollment(self):
        allow_self_enrollment = frappe.db.get_single_value(
            "LMS Settings",
            "allow_self_enrollment"
        )

        if not allow_self_enrollment:
            if frappe.session.user == self.student:
                frappe.throw(
                    _("Self enrollment is currently disabled. Please contact an administrator.")
                )