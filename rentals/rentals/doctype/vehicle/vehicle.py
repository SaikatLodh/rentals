# Copyright (c) 2026, saikat lodh and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Vehicle(Document):
	def before_save(self):
		self.title = f"{self.make} {self.model}, {self.year}"
		pass
