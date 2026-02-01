"""
AI 消費分類器
"""
from typing import List
from anthropic import Anthropic


CATEGORIES = [
    "餐飲", "交通", "購物", "訂閱", 
    "生活", "娛樂", "滑雪", "其他"
]

CLASSIFY_PROMPT = """你是一個消費分類專家。請將以下消費分類到最適合的類別。

分類選項：{categories}

消費資訊：
商家：{merchant}
金額：{amount}

請只回答分類名稱，不要有其他文字。
"""


class ExpenseClassifier:
    """消費分類器"""
    
    def __init__(self, api_key: str = None):
        self.client = Anthropic(api_key=api_key)
    
    def classify(self, merchant: str, amount: float) -> str:
        """分類單筆消費"""
        prompt = CLASSIFY_PROMPT.format(
            categories="、".join(CATEGORIES),
            merchant=merchant,
            amount=amount,
        )
        
        response = self.client.messages.create(
            model="claude-3-5-haiku-20241022",
            max_tokens=50,
            messages=[{"role": "user", "content": prompt}],
        )
        
        category = response.content[0].text.strip()
        
        # 驗證回傳的分類是否有效
        if category not in CATEGORIES:
            return "其他"
        
        return category
    
    def classify_batch(self, transactions: List[dict]) -> List[str]:
        """批量分類消費"""
        return [
            self.classify(t["merchant"], t["amount"])
            for t in transactions
        ]
