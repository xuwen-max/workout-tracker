# 每日锻炼记录（可安装网页应用）

一个单页的锻炼打卡工具：按天记录每个动作的组数/次数/分钟/公里。

- 白天 / 黑夜主题切换，跟随系统偏好，手动切换后记住选择
- 动作目标值 + 今日完成进度条，点数字可直接输入
- 打卡日历热力图（按月，颜色深浅表示当天总量）
- 组间休息倒计时（60/90/120 秒，可关闭）
- 每日提醒（应用在后台运行时发通知）
- 历史记录、复制昨日计划、导出/导入 JSON 备份
- 数据只保存在浏览器本地（localStorage），不上传服务器
- 支持离线使用（Service Worker 缓存）
- 可以「安装到桌面」，像 App 一样全屏打开

## 部署

本站通过 GitHub Pages 发布：<https://xuwen-max.github.io/workout-tracker/>

## 本地预览

```bash
python -m http.server 8123
# 打开 http://localhost:8123
```

## 文件

| 文件 | 作用 |
| --- | --- |
| `index.html` | 应用本体（界面 + 逻辑 + 本地存储） |
| `manifest.webmanifest` | 应用名称、图标、启动方式 |
| `sw.js` | 离线缓存 |
| `icons/` | 桌面图标（含 maskable） |
| `tools/gen-icons.py` | 图标生成脚本 |
