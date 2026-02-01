"""
Auto Expense - 主程序
"""
import os
from dotenv import load_dotenv

from .parser import get_parser, Transaction
from .classifier import ExpenseClassifier
from .sheets import SheetsWriter


load_dotenv()


def process_bill(
    pdf_path: str,
    bank: str,
    spreadsheet_id: str,
) -> dict:
    """
    處理帳單
    
    Args:
        pdf_path: 帳單 PDF 路徑
        bank: 銀行名稱 (esun, cathay, etc.)
        spreadsheet_id: Google Sheets ID
    
    Returns:
        處理結果摘要
    """
    # 1. 解析帳單
    parser = get_parser(bank)
    if not parser:
        raise ValueError(f"不支援的銀行: {bank}")
    
    transactions = parser.parse(pdf_path)
    
    if not transactions:
        return {"status": "error", "message": "無法解析帳單"}
    
    # 2. AI 分類
    classifier = ExpenseClassifier()
    
    for t in transactions:
        t.category = classifier.classify(t.merchant, t.amount)
    
    # 3. 寫入 Google Sheets
    # TODO: 取得 credentials
    # writer = SheetsWriter(credentials, spreadsheet_id)
    # count = writer.append_transactions(transactions)
    
    # 4. 回傳結果
    total = sum(t.amount for t in transactions)
    
    return {
        "status": "success",
        "count": len(transactions),
        "total": total,
        "categories": {
            cat: sum(t.amount for t in transactions if t.category == cat)
            for cat in set(t.category for t in transactions)
        },
    }


if __name__ == "__main__":
    # 測試用
    import sys
    
    if len(sys.argv) < 3:
        print("Usage: python -m src.main <pdf_path> <bank>")
        sys.exit(1)
    
    result = process_bill(
        pdf_path=sys.argv[1],
        bank=sys.argv[2],
        spreadsheet_id=os.getenv("SPREADSHEET_ID", ""),
    )
    
    print(result)
