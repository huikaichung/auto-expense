# Auto Expense 自動記帳助手

> 信用卡帳單自動解析與分類

## 功能

1. 📧 接收轉寄的帳單 Email
2. 📄 解析帳單 PDF
3. 🤖 AI 自動分類消費
4. 📊 寫入 Google Sheets

## 流程

```
收到帳單 Email → 轉寄給 Sharon → 解析 PDF → AI 分類 → 寫入 Excel → 通知完成
```

## 支援銀行

### Phase 1 (MVP)
- [ ] 玉山銀行
- [ ] 國泰世華

### Phase 2
- [ ] 中國信託
- [ ] 富邦
- [ ] 其他

## 分類

| 分類 | 關鍵字範例 |
|------|------------|
| 餐飲 | 麥當勞、星巴克、全聯 |
| 交通 | 台鐵、高鐵、Uber |
| 購物 | 蝦皮、MOMO、Amazon |
| 訂閱 | Netflix、Spotify、ChatGPT |
| 生活 | 台電、水費、電信 |
| 娛樂 | 電影、遊戲、KTV |
| 滑雪 | 雪票、裝備、民宿 |

## 技術棧

- Python (PDF 解析)
- Claude API (分類)
- Google Sheets API (輸出)

## 使用方式

1. 收到信用卡帳單 email
2. 轉寄到 Sharon 的 email
3. 等待完成通知
4. 查看 Google Sheets

## 開發

```bash
pip install -r requirements.txt
python main.py
```
