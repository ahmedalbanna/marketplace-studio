SELECT 'ToDo' AS doctype, COUNT(*) AS n FROM tabToDo
UNION ALL SELECT 'Customer', COUNT(*) FROM tabCustomer
UNION ALL SELECT 'Supplier', COUNT(*) FROM tabSupplier
UNION ALL SELECT 'Item', COUNT(*) FROM tabItem
UNION ALL SELECT 'Item Group', COUNT(*) FROM `tabItem Group`
UNION ALL SELECT 'Brand', COUNT(*) FROM tabBrand
UNION ALL SELECT 'Contact', COUNT(*) FROM tabContact
UNION ALL SELECT 'Lead', COUNT(*) FROM tabLead
UNION ALL SELECT 'Note', COUNT(*) FROM tabNote
UNION ALL SELECT 'Sales Order', COUNT(*) FROM `tabSales Order`
UNION ALL SELECT 'Quotation', COUNT(*) FROM tabQuotation
UNION ALL SELECT 'Website Item', COUNT(*) FROM `tabWebsite Item`
