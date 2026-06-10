// Copyright (c) 2026, renad and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Student Enrollment", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on("Student Enrollment", {

	course(frm) {

		if (!frm.doc.course) return;

		frappe.call({
			method: "lms.lms.doctype.course_statistics.course_statistics.get_course_statistics",
			args: {
				course: frm.doc.course
			},
			callback(r) {

				let data = r.message;

				frm.set_value(
					"remaining_seats",
					data.remaining_seats
				);

				frm.set_intro(
					__("Maximum Students: {0}<br>Enrolled: {1}<br>Remaining Seats: {2}",
					[
						data.maximum_students,
						data.enrolled_students,
						data.remaining_seats
					]),
					"blue"
				);
			}
		});
	},

	before_save(frm) {

		if (frm.doc.remaining_seats <= 0) {
			frappe.throw(
				__("This course is already full.")
			);
		}
	}
});