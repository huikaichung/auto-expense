"""
帳單 PDF 解析器
"""
from abc import ABC, abstractmethod
from typing import List
from dataclasses import dataclass
from datetime import date
import re


@dataclass
class Transaction:
    """消費明細"""
    date: date
    merchant: str
    amount: float
    category: str = ""
    card_type: str = ""
    note: str = ""


class BillParser(ABC):
    """帳單解析器基類"""
    
    @abstractmethod
    def parse(self, pdf_path: str) -> List[Transaction]:
        """解析帳單 PDF"""
        pass


class EsunBillParser(BillParser):
    """玉山銀行帳單解析器"""
    
    def parse(self, pdf_path: str) -> List[Transaction]:
        # TODO: 實作玉山帳單解析
        # 1. 讀取 PDF
        # 2. 提取文字
        # 3. 正則匹配交易明細
        transactions = []
        return transactions


class CathayBillParser(BillParser):
    """國泰世華帳單解析器"""
    
    def parse(self, pdf_path: str) -> List[Transaction]:
        # TODO: 實作國泰帳單解析
        transactions = []
        return transactions


def get_parser(bank: str) -> BillParser:
    """根據銀行取得對應的解析器"""
    parsers = {
        "esun": EsunBillParser(),
        "cathay": CathayBillParser(),
    }
    return parsers.get(bank.lower())
