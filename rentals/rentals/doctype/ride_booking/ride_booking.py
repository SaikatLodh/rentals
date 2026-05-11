# Copyright (c) 2026, saikat lodh and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document


class RideBooking(Document):
	def validate(self):
		if not self.rate:
			frappe.throw("Rate is required in Ride Booking.")

		total_distance = 0
		
		for item in self.items:
			if item.distance:	
				total_distance += item.distance
		
		self.total_amount = total_distance * self.rate

		print(f"Total Distance: {total_distance}, Rate: {self.rate}, Total Amount: {self.total_amount}")

