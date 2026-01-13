# Odoo_Developer_Invoice_Meter_Reading

## Purpose

This module extends Odoo's Accounting module to add meter reading functionality to customer invoices. It introduces Previous, New, and Actual meter readings and automatically sets invoice quantity based on actual usage.

## Installation

1.	Copy the module folder into your Odoo addons directory.
2.	Restart the Odoo server.
3.	Enable Developer Mode.
4.	Update the Apps List.
5.	Install "Invoice Meter Readings".

## How to Test

1.	Create a customer.
2.	Create and post an invoice with a product and enter a New reading.
3.	Create a second invoice for the same customer and product.
4.	The Previous reading will auto-fill from the last invoice.
5.	Actual and Quantity will auto-calculate.

## Dependencies

⦁	Odoo Accounting module

## Assumptions

⦁	One meter per product per customer

⦁	Uses last posted invoice only
