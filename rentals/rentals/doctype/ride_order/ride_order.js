// Copyright (c) 2026, saikat lodh and contributors
// For license information, please see license.txt

frappe.ui.form.on("Ride Order", {
    refresh(frm) {


        if (frm.doc.status === "New") {
            frm.add_custom_button("Accept", () => {
                frm.set_value("status", "Accepted");
                frm.save();
            }, "Status");

            frm.add_custom_button("Reject", () => {
                frm.set_value("status", "Rejected");
                frm.save();
            }, "Status");
        }

        set_status_color(frm);
    },

    status(frm) {
        set_status_color(frm);
    },
});

function set_status_color(frm) {
    const status = (frm.doc.status || "").trim();
    let bgColor = "";
    let textColor = "#000";

    if (status === "Accepted") {
        bgColor = "#d4edda"; // light green
        textColor = "#155724";
    } else if (status === "Rejected") {
        bgColor = "#f8d7da"; // light red
        textColor = "#721c24";
    } else if (status === "New") {
        bgColor = "#fff3cd"; // light yellow
        textColor = "#856404";
    }

    if (frm.fields_dict.status && frm.fields_dict.status.input) {
        $(frm.fields_dict.status.input).css({
            "background-color": bgColor,
            "color": textColor
        });
    }
}
