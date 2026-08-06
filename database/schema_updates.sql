-- اضافه کردن فیلدهای جدید به جدول report_history
ALTER TABLE report_history ADD COLUMN report_category TEXT DEFAULT 'performance';
ALTER TABLE report_history ADD COLUMN report_code TEXT DEFAULT 'monthly_income';
ALTER TABLE report_history ADD COLUMN fiscal_year INTEGER;
ALTER TABLE report_history ADD COLUMN fiscal_period INTEGER;
