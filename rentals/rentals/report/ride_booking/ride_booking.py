# Copyright (c) 2026, saikat lodh and contributors
# For license information, please see license.txt

import frappe

def execute(filters=None):
    columns = [
        {"fieldname": "make", "label": "Make", "fieldtype": "Data", "width": 150},
        {"fieldname": "total_revenue", "label": "Total Revenue", "fieldtype": "Currency", "width": 150},
    ]

    # Using SQL for a proper join between Ride Booking and Vehicle
    data = frappe.db.sql("""
        SELECT 
            v.make, 
            SUM(rb.total_amount) AS total_revenue
        FROM 
            `tabRide Booking` rb
        LEFT JOIN 
            `tabVehicle` v ON rb.vehical = v.name
        WHERE 
            rb.docstatus = 1
        GROUP BY 
            v.make
    """, as_dict=True)

    chart = get_chart(data)
    report_summary = get_report_summary(data)

    return columns, data, None, chart, report_summary

def get_chart(data):
    if not data:
        return None

    return {
        "data": {
            "labels": [d.get("make") or "Unknown" for d in data],
            "datasets": [
                {
                    "name": "Revenue",
                    "values": [d.get("total_revenue") for d in data]
                }
            ],
        },
        "type": "bar",
        "colors": ["#7cd6fd"]
    }

def get_report_summary(data):
    if not data:
        return None

    total_revenue = sum([d.get("total_revenue") for d in data])

    return [
        {
            "value": total_revenue,
            "indicator": "Green",
            "label": "Total Revenue",
            "datatype": "Currency",
        }
    ]
