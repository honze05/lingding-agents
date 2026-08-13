<p align="center">
  <img src="assets/logo.png" width="120" alt="灵町">
</p>

<h1 align="center">灵町100问选题智能体</h1>

<p align="center">
  <strong>从客户真实问题生成100条精准IP短视频选题</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/版本-v1.0.0-c9a96e" alt="version">
  <img src="https://img.shields.io/badge/平台-WorkBuddy-1D9E75" alt="platform">
  <img src="https://img.shields.io/badge/出品-灵町-c9a96e" alt="brand">
</p>

---

## 简介

灵町100问选题智能体是一款帮企业IP快速生成100条精准短视频选题的智能体。通过 Web 搜索采集客户真实问题 + AI 分类分层，输出可直接用于拍摄的选题库。

核心理念：**用户不会搜索"给我拍个视频讲讲你的故事"，但会搜索"XX行业怎么选""XX服务靠谱吗"。把这些真实问题转成选题，就是最高效的内容策略。**

---

## 包含内容

| 文件/目录 | 用途 |
|-----------|------|
| `SKILL.md` | WorkBuddy 技能定义（核心系统提示词） |
| `manifest.yaml` | 技能元数据（名称/版本/触发词） |
| `references/intent_tags.json` | 17类用户意图标签定义 |
| `references/ip_mapping.json` | 两层IP框架与意图映射规则 |
| `references/methodology.md` | 方法论手册（选题来源逻辑/两层IP框架/17类意图） |
| `references/template.html` | 选题 HTML 输出模板（暗色杂志风） |
| `docs/使用说明书.html` | 暗色杂志风使用说明书（浏览器打开） |
| `docs/快速开始.md` | 5 分钟上手指南 |
| `assets/logo.png` | 灵町品牌 logo |
| `CHANGELOG.md` | 版本更新日志 |
| `LICENSE.md` | 使用许可声明 |

---

## 安装方式

### 方式一：Skill 安装

1. 将整个文件夹复制到 WorkBuddy 技能目录：
   ```
   ~/.workbuddy/skills/enterprise-100-questions/
   ```
2. 确保 `references/` 下的 JSON 文件完整
3. 重启 WorkBuddy 或刷新技能列表
4. 在对话框输入「生成选题」即可触发

### 方式二：企业后台分发

1. 将 `SKILL.md` + `manifest.yaml` + `references/` 打包为 `.zip`
2. 登录 WorkBuddy 企业管理后台 → AI资源管理 → Skill管理
3. 上传 Skill 包，配置分类和下发策略
4. 团队成员即可在客户端直接使用

---

## 使用流程

```
提供行业信息 → Web搜索采集(10轮+) → 同行视频采集(可选) → 清洗去重 → 17类意图分类 → IP层级映射 → 生成100条选题 → 导出HTML
```

**需要提供的信息：**

| 字段 | 示例 |
|------|------|
| 行业类型 | B2B / B2C / B2B+B2C |
| 具体行业 | 汽配、餐饮、装修等 |
| 主营产品 | 具体卖什么 |
| 客户画像 | 修理厂采购、宝妈等 |
| IP角色 | 创始人IP / 销售IP |
| 平台偏好 | 抖音 / 视频号 / 小红书 |

---

## 核心方法论

### 两层IP框架

| 层级 | 核心目标 | 占比 |
|------|---------|------|
| 创始人IP | 建立品牌信任和行业权威 | 30-35% |
| 销售IP | 展示专业能力+直接获客转化 | 65-70% |

### 17类用户意图

- **通用（6类）**：价格疑虑、质量验证、避坑指南、品牌信任、行业趋势、售后保障
- **B2B专属（4类）**：交期时效、渠道信任、适配匹配、经营能力
- **B2C专属（6类）**：使用体验、对比测评、新手入门、消费决策、口碑评价、场景适配
- **兜底（1类）**：其他

详细方法论请阅读 `references/methodology.md`。

---

## 版本信息

- 版本：v1.0.0
- 出品：灵町
- 适配平台：WorkBuddy
- 发布日期：2026-08-06

---

<p align="center">
  <img src="assets/logo.png" width="80" alt="灵町">
  <br>
  <small>© 2026 灵町. 保留所有权利。</small>
</p>

---

## 更新与溯源

本包最新版本与历史版本请访问灵町智能体包仓库：

- **仓库地址**：https://github.com/<owner>/lingding-agents
- **许可证**：CC BY-NC 4.0（非商业使用，商业授权请联系灵町团队）
