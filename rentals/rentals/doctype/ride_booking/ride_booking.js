// Copyright (c) 2026, saikat lodh and contributors
// For license information, please see license.txt

frappe.ui.form.on("Ride Booking", {
	refresh(frm) {
		frm.trigger("calculate_total_amount");
	},

	rate(frm) {
		frm.trigger("calculate_total_amount");
	},

	items_add(frm) {
		frm.trigger("calculate_total_amount");
	},

	items_remove(frm) {
		frm.trigger("calculate_total_amount");
	},

	calculate_total_amount(frm) {
		let total_distance = 0;
		for (let item of frm.doc.items || []) {
			total_distance += item.distance || 0;
		}
		const total_amount = total_distance * (frm.doc.rate || 0);
		frm.set_value("total_amount", total_amount);
	}
});

frappe.ui.form.on("Ride Booking Items", {
	distance(frm) {
		frm.trigger("calculate_total_amount");
	}
});
