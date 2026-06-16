import frappe

def course_permission_query(user):
    if not user or user == "Guest":
        return ""

    roles = frappe.get_roles(user)

    if "LMS Student" in roles:
        return f"""
            `tabCourse`.name in (
                select course
                from `tabStudent Enrollment`
                where student = '{user}'
            )
        """

    return ""