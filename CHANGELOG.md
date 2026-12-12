# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.0] - 2026-11-28

### 新增
- `parse_date()`:四种格式 + 中文日期 + today/今天/昨天/明天 相对词;不存在的日期明确报错
- `parse_duration()`:d/w/mo/y 单位与任意组合、负数;整串校验拒绝 `2mod` 之类粘连
- `add()`:年月日加减,**月末日钳位**(1/31 + 1mo → 2/28,闰年 2/29),跨年进位
- `diff_days()` / `workdays_between()`:差值带符号;工作日含两端、跳过周末、负区间取负、常数长度算法
- `weekday_name()` / `is_workday()` / `next_workday()`
- CLI:add / diff / workdays / weekday 四个子命令,`--json` 全支持
- 26 个单元测试;GitHub Actions 构建真实 wheel 后于三系统 × 三 Python 版本 CI

### 修复
- CLI 标准流统一 UTF-8,旧编码控制台(如英文 Windows 的 cp1252)下中文输出不再崩溃

### 改进
- CI 构建真实 wheel 并离线安装,在仓库外运行已安装冒烟与全部测试;新增 cp1252 控制台回归测试
- sdist 包含更新日志与测试文件
