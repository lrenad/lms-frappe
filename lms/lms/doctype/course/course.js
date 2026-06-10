// Copyright (c) 2026, renad and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Course", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on("Course", {
	refresh(frm) {
		if (!frm.is_new()) {
			frm.add_custom_button(__("Enroll Student"), () => {

				let dialog = new frappe.ui.Dialog({
					title: __("Enroll Student"),
					fields: [
						{
							label: __("Student"),
							fieldname: "student",
							fieldtype: "Link",
							options: "User",
							reqd: 1
						}
					],
					primary_action_label: __("Enroll"),
					primary_action(values) {

						frappe.call({
							method: "lms.lms.doctype.course.course.enroll_student",
							args: {
								course: frm.doc.name,
								student: values.student
							},
							callback(r) {
								if (!r.exc) {
									frappe.msgprint(__("Student enrolled successfully."));
									dialog.hide();
								}
							}
						});
					}
				});

				dialog.show();
			});
		}
	}
});