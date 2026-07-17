from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from pathlib import Path
from datetime import datetime
from domain.models.report_type import ReportType

class BaseParser(ABC):
    \"\"\"
    کلاس پایه برای تمام پارسرهای گزارش
    این کلاس به عنوان یک interface برای پیاده‌سازی پارسرهای مختلف عمل می‌کند
    \"\"\"
    
    def __init__(self):
        self.supported_types: list = []
        self.created_at = datetime.now()
    
    @abstractmethod
    def parse(self, file_path: Path, report_type: ReportType) -> Dict[str, Any]:
        \"\"\"
        متد انتزاعی برای پردازش فایل و استخراج داده‌ها
        
        Args:
            file_path: مسیر فایل ورودی
            report_type: نوع گزارش مورد نظر
            
        Returns:
            دیکشنری حاوی داده‌های استخراج‌شده
        \"\"\"
        pass
    
    def validate_file(self, file_path: Path) -> bool:
        \"\"\"
        اعتبارسنجی فایل ورودی
        
        Args:
            file_path: مسیر فایل
            
        Returns:
            True اگر فایل معتبر باشد
        \"\"\"
        if not file_path.exists():
            raise FileNotFoundError(f"فایل {file_path} یافت نشد")
        
        if not file_path.is_file():
            raise ValueError(f"{file_path} یک فایل معتبر نیست")
        
        valid_extensions = ['.xlsx', '.xls', '.csv']
        if file_path.suffix.lower() not in valid_extensions:
            raise ValueError(f"پسوند فایل {file_path.suffix} پشتیبانی نمی‌شود. پسوندهای مجاز: {valid_extensions}")
        
        return True
    
    def get_metadata(self, file_path: Path) -> Dict[str, Any]:
        \"\"\"
        استخراج متادیتای فایل
        
        Args:
            file_path: مسیر فایل
            
        Returns:
            دیکشنری حاوی متادیتا
        \"\"\"
        import os
        
        stat = file_path.stat()
        return {
            'file_name': file_path.name,
            'file_size': stat.st_size,
            'created_at': datetime.fromtimestamp(stat.st_ctime).isoformat(),
            'modified_at': datetime.fromtimestamp(stat.st_mtime).isoformat(),
            'file_extension': file_path.suffix
        }
    
    def supports_type(self, report_type: ReportType) -> bool:
        \"\"\"
        بررسی اینکه آیا این پارسر از نوع گزارش مشخصی پشتیبانی می‌کند
        
        Args:
            report_type: نوع گزارش
            
        Returns:
            True اگر پشتیبانی شود
        \"\"\"
        return report_type.code in self.supported_types
