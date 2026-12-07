from . import __version__ as app_version

app_name = "chemtech_custom_app"
app_title = "ChemTech"
app_publisher = "abc"
app_description = "ChemTech"
app_icon = "octicon octicon-file-directory"
app_color = "grey"
app_email = "admin@example.com"
app_license = "MIT"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/chemtech_custom_app/css/chemtech_custom_app.css"
# app_include_js = "/assets/chemtech_custom_app/js/chemtech_custom_app.js"

# include js, css files in header of web template
# web_include_css = "/assets/chemtech_custom_app/css/chemtech_custom_app.css"
# web_include_js = "/assets/chemtech_custom_app/js/chemtech_custom_app.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "chemtech_custom_app/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
#	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Installation
# ------------

# before_install = "chemtech_custom_app.install.before_install"
# after_install = "chemtech_custom_app.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "chemtech_custom_app.uninstall.before_uninstall"
# after_uninstall = "chemtech_custom_app.uninstall.after_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "chemtech_custom_app.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
#	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"chemtech_custom_app.tasks.all"
# 	],
# 	"daily": [
# 		"chemtech_custom_app.tasks.daily"
# 	],
# 	"hourly": [
# 		"chemtech_custom_app.tasks.hourly"
# 	],
# 	"weekly": [
# 		"chemtech_custom_app.tasks.weekly"
# 	]
# 	"monthly": [
# 		"chemtech_custom_app.tasks.monthly"
# 	]
# }

# Testing
# -------

# before_tests = "chemtech_custom_app.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "chemtech_custom_app.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "chemtech_custom_app.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]


# User Data Protection
# --------------------

user_data_fields = [
	{
		"doctype": "{doctype_1}",
		"filter_by": "{filter_by}",
		"redact_fields": ["{field_1}", "{field_2}"],
		"partial": 1,
	},
	{
		"doctype": "{doctype_2}",
		"filter_by": "{filter_by}",
		"partial": 1,
	},
	{
		"doctype": "{doctype_3}",
		"strict": False,
	},
	{
		"doctype": "{doctype_4}"
	}
]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"chemtech_custom_app.auth.validate"
# ]

# Translation
# --------------------------------

# Make link fields search translated document names for these DocTypes
# Recommended only for DocTypes which have limited documents with untranslated names
# For example: Role, Gender, etc.
# translated_search_doctypes = []

doctype_js = {"Supplier" : "public/supplier.js",
              "Purchase Invoice" : "public/purchase_invoice.js",
              "Batch":"public/batch.js",
              "Item":"public/item.js",
              "Customer":"public/customer.js",
              "Price List":"public/price_list.js",
              "Payment Entry":"public/payment_entry.js",
              "Sales Invoice":"public/sales_invoice.js",
              }

doctype_list_js = {"Item": "public/item_list.js"}

# Fixtures
# --------

fixtures = [
    {
        "dt": "Custom Field",
        "filters": [
            [
                "name",
                "in",
                [
                    "Purchase Order Item-custom_cas_no",
                ],
            ]
        ],
    }
]



doc_events = {
    "Sales Invoice": {
        "validate": [
            "chemtech_custom_app.chemtech.custom_script.sales_invoice.validate_sales_invoice",
            "chemtech_custom_app.chemtech.custom_script.inter_company.validate_inter_company_transfer",
            "chemtech_custom_app.chemtech.custom_script.sales_invoice_attachment.update_attachment_status",
        ],
        "before_update_after_submit": "chemtech_custom_app.chemtech.custom_script.sales_invoice_attachment.update_attachment_status",
        "on_submit": "chemtech_custom_app.chemtech.custom_script.inter_company.make_purchase_invoice_for_internal_customer",
    },
    "Delivery Note": {
        "validate": "chemtech_custom_app.chemtech.custom_script.delivery_note.validate_delivery_note"
    },
    "Customer": {
        "validate": "chemtech_custom_app.chemtech.custom_script.customer.set_account_code"
    },
    "Contact": {
        "before_insert": "chemtech_custom_app.chemtech.custom_script.contact.validate_unique_contact"
    },
}


scheduler_events = {
    "hourly": [
        "chemtech_custom_app.chemtech.custom_script.scheduler_events.item.update_balance_quantity"
    ]
}


whitelisted_methods = {
    "chemtech_custom_app.chemtech.custom_script.stock_order_planning.get_item_stock_data": "chemtech_custom_app.chemtech.custom_script.stock_order_planning.get_item_stock_data",
    "chemtech_custom_app.chemtech.custom_script.must_stock.get_all_item_data": "chemtech_custom_app.chemtech.custom_script.must_stock.get_all_item_data",
    "chemtech_custom_app.chemtech.api.item_api.upsert_item": "chemtech_custom_app.chemtech.api.item_api.upsert_item",
    "chemtech_custom_app.chemtech.api.customer_api.upsert_customer": "chemtech_custom_app.chemtech.api.customer_api.upsert_customer"
}