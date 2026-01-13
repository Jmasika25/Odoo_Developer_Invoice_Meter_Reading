{
    # Human-readable module name shown in Odoo Apps
    'name': 'Invoice Meter Readings',

    # Module version
    #'version': '1.0',

    # Short description shown in Apps list
    'summary': 'Adds meter reading columns to customer invoices',

    # Longer description (optional but good practice)
    'description': 'Adds Previous, New, and Actual meter reading columns to invoices.',

    # Author name (not mandatory, but professional)
    'author': 'Name',

    # IMPORTANT:
    # This module depends on the Accounting module
    # Without this, invoices do not exist
    'depends': ['account'],

    # XML files to load when the module installs
    'data': [
        'views/account_move_views.xml',
        'reports/invoice_report.xml',
    ],

    # Module can be installed
    'installable': True,

    # Not a main application
    'application': False,
}
