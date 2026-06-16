frappe.ui.form.on("Student Enrollment", {

	setup(frm) {
		frm.set_query("invitation_code", function () {
			return {
				filters: {
					course: frm.doc.course,
					status: "Available"
				}
			};
		});
	},

	course(frm) {

		frm.set_value("invitation_code", null);

		if (!frm.doc.course) return;

		// existing code...
	},

	before_save(frm) {

		if (frm.doc.remaining_seats <= 0) {
			frappe.throw(
				__("This course is already full.")
			);
		}
	}
});