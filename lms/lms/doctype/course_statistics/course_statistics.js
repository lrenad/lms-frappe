frappe.ui.form.on("Course Statistics", {

	refresh(frm) {
		frm.disable_save();
	},

	course(frm) {

		if (!frm.doc.course) return;

		frappe.call({
			method:
			"lms.lms.doctype.course_statistics.course_statistics.get_course_statistics",
			args: {
				course: frm.doc.course
			},
			callback(r) {

				let data = r.message;

				frm.set_value(
					"max_student",
					data.max_student
				);

				frm.set_value(
					"enrolled_students",
					data.enrolled_students
				);

				frm.set_value(
					"remaining_seats",
					data.remaining_seats
				);

				frm.set_value(
					"number_of_lessons",
					data.number_of_lessons
				);

				frm.set_value(
					"duration",
					data.duration
				);
			}
		});
	}
});