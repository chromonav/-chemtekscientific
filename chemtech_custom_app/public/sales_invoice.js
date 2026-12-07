frappe.ui.form.on("Sales Invoice", {
	setup(frm) {
		// Replace the stock "Permanently Cancel?" Yes/No prompt of the form's Cancel
		// action with an explicit one. The cancel-all-linked-documents path
		// (skip_confirm = true) has already been confirmed by the user, so it is untouched.
		if (frm._chemtech_cancel_confirm) return;
		frm._chemtech_cancel_confirm = true;

		const standard_cancel = frm._cancel.bind(frm);
		frm._cancel = function (btn, callback, on_error, skip_confirm) {
			if (skip_confirm) {
				return standard_cancel(btn, callback, on_error, skip_confirm);
			}

			frappe.confirm(
				__("Are you sure you want to cancel Sales Invoice {0}? This action cannot be undone.", [
					frm.docname,
				]),
				() => standard_cancel(btn, callback, on_error, true),
				() => frm.handle_save_fail(btn, on_error),
				__("Yes, Cancel"),
				__("No, Go Back")
			);
		};
	},
});
