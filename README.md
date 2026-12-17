> **已并入 [pykit](https://github.com/JAKE1266/pykit)，请使用 pykit datecalc** — 本仓库保留为历史参考。

# datecalc

零依赖的日期计算命令行工具:加减时长(**月末日钳位**)、两日期差值、工作日统计(跳过周末)、星期查询。支持 `today` / `明天` 等相对词与 `30d` / `2w` / `3mo` / `1y2mo` 组合时长。只依赖 Python 标准库。

## 特性

- **加减时长** — `add`:`30d` / `2w` / `3mo` / `1y2mo3d`,负数前移;年月与天数可任意组合
- **末日钳位** — 1 月 31 日加一个月是 2 月 28 日(闰年 2 月 29 日),**不会静默溢出到 3 月**;闰年 2 月 29 日加一年落回 2 月 28 日
- **差值与工作日** — `diff` 给出相差天数与其中工作日数;`workdays` 统计区间(含两端),负区间返回负值,长度不随跨度增长
- **星期查询** — `weekday` 返回周几,周末顺带给出下一个工作日
- **宽容解析** — `2026-11-28` / `2026/11/28` / `20261128` / `2026年11月28日` / `today` / `明天` 都认;不存在的日期(2 月 30 日)明确报错
- **JSON 输出** — 每个子命令 `--json`
- **零依赖** — 仅标准库(datetime / calendar / re / argparse)

## 安装

```bash
pip install .        # 本地安装
# 或直接运行
python -m datecalc --help
```

## 使用

```bash
# 30 天后是哪天
datecalc add 2026-11-28 30d

# 月末钳位:1 月 31 日 + 1 个月
datecalc add 2026-01-31 1mo          # → 2026-02-28

# 两个日期差多少天、其中多少工作日
datecalc diff 2026-01-01 2026-11-28

# 区间工作日(做项目排期)
datecalc workdays 2026-11-02 2026-11-08

# 今天是周几?周六顺带提示下一个工作日
datecalc weekday today

# 组合时长与负数
datecalc add today 1y2mo-10d

# JSON 供脚本消费
datecalc diff 2026-01-01 2026-11-28 --json
```

### 输出示例

```text
$ datecalc add 2026-01-31 1mo
2026-01-31 + 1mo = 2026-02-28(周六)

$ datecalc diff 2026-01-01 2026-11-28
2026-01-01 → 2026-11-28:相差 331 天(其中工作日 237 天)

$ datecalc weekday 2026-11-28
2026-11-28 是周六(周末);下一个工作日 2026-11-30
```

### API

```python
from datecalc import parse_date, parse_duration, add, diff_days, workdays_between

add(parse_date("2026-01-31"), months=1)     # 2026-02-28(钳位)
add(parse_date("2024-02-29"), years=4)      # 2028-02-29
diff_days(parse_date("2026-01-01"), parse_date("2026-11-28"))  # 331
workdays_between(parse_date("2026-11-2"), parse_date("2026-11-8"))  # 5
```

- `parse_date(text, *, base=None)` — 相对词相对 `base`(默认今天)解析;不存在的日期抛 `ValueError`
- `parse_duration(text)` — 返回 `{"days", "months", "years"}`;非法串抛 `ValueError`
- `add(base, *, days, months, years)` — 末日钳位;`workdays_between(a, b)` — 含两端、跳过周末

### 工作日的边界

只按周一至周五判断,**不含法定节假日/调休数据**(那需要每年维护)。`next_workday` 含当天——当天已是工作日则原样返回。

## 测试

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

26 个单元测试:四种日期格式与相对词、时长单/组合/负数与非法串、月末钳位(平年/闰年/负向)、闰年加年、跨年进位、差值符号、工作日整周/部分周/周末端点/负区间、星期名 + CLI 端到端(各子命令/JSON/相对词/错误处理、非 UTF-8 终端)。

## CI

GitHub Actions 构建 wheel/sdist 后,在 ubuntu-24.04 / windows / macos × Python 3.9 / 3.11 / 3.13 的九个组合中离线安装真实 wheel,并于仓库外运行已安装冒烟与全部测试。

## License

MIT

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [wordfreq](https://github.com/JAKE1266/wordfreq) 词频统计 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
