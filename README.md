# sirui0112.github.io

个人网页工具合集，GitHub Pages 发布在 https://sirui0112.github.io/ 。

| 路径 | 工具 |
|---|---|
| `/` | 总入口 |
| `/mind-journal/` | 心绪随记（日记数据在私有仓库 `mind-journal-data`） |
| `/daily-tracker/` | 生活流水账 |
| `/market/` | 市场日报（数据在私有仓库 `financial-market-daily` 的 `data/latest.json`，页面用 token 读取，可复用心绪随记的 token） |
| `/mystery-manor/` | Mystery Manor 逻辑推理小游戏（没有任何数据） |
| `/sg-tax/` | 新加坡副业税务：个体户 vs 私人公司计算器 + 说明（单文件，没有数据，不是 PWA，不用 build.py） |

每个子文件夹是一个独立的 PWA。改完某个工具的 `index.html` 后，先在它的文件夹里跑 `python3 build.py`，再提交。
