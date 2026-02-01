"""
Google Sheets 寫入器
"""
from typing import List
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

from .parser import Transaction


class SheetsWriter:
    """Google Sheets 寫入器"""
    
    def __init__(self, credentials: Credentials, spreadsheet_id: str):
        self.service = build("sheets", "v4", credentials=credentials)
        self.spreadsheet_id = spreadsheet_id
    
    def append_transactions(
        self, 
        transactions: List[Transaction],
        sheet_name: str = "消費明細"
    ) -> int:
        """
        寫入消費明細到試算表
        
        Returns:
            寫入的筆數
        """
        # 準備資料
        values = [
            [
                t.date.strftime("%Y-%m-%d"),
                t.merchant,
                t.amount,
                t.category,
                t.card_type,
                t.note,
            ]
            for t in transactions
        ]
        
        # 寫入
        body = {"values": values}
        
        result = self.service.spreadsheets().values().append(
            spreadsheetId=self.spreadsheet_id,
            range=f"{sheet_name}!A:F",
            valueInputOption="USER_ENTERED",
            body=body,
        ).execute()
        
        return result.get("updates", {}).get("updatedRows", 0)
    
    def get_monthly_summary(self, year: int, month: int) -> dict:
        """取得月度摘要"""
        # TODO: 實作月度摘要查詢
        return {}
