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

# lms_invitation/permissions.py

def invitation_code_permission_query(user):
    if "LMS Instructor" in frappe.get_roles(user):
        return f"""
            `tabInvitation Code`.course in (
                select name
                from `tabCourse`
                where owner = '{user}'
            )
        """

    return ""

# lms_invitation/permissions.py

def invitation_code_has_permission(doc, user=None, permission_type=None):
    user = user or frappe.session.user

    roles = frappe.get_roles(user)

    if "LMS Administrator" in roles:
        return True

    if "Invitation Manager" in roles:
        return True

    if "LMS Instructor" in roles:
        return frappe.db.exists(
            "Course",
            {
                "name": doc.course,
                "owner": user
            }
        )

    return False