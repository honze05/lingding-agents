<p align="center">
  <img src="assets/logo.png" width="120" alt="灵町">
</p>

<h1 align="center">灵町IP访谈策划师</h1>

<p align="center">
  <strong>企业个人IP访谈提纲智能生成系统</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/版本-v1.0.0-c9a96e" alt="version">
  <img src="https://img.shields.io/badge/平台-WorkBuddy-1D9E75" alt="platform">
  <img src="https://img.shields.io/badge/出品-灵町-c9a96e" alt="brand">
</p>

---

## 简介

灵町IP访谈策划师是一款专精于「企业个人IP访谈」的智能体。输入嘉宾基本信息，即可自动生成以人为核心、软带企业的完整访谈提纲。

核心理念：**让观众记住这个人，顺带记住这家企业。**

---

## 包含内容

| 文件/目录 | 用途 |
|-----------|------|
| `SKILL.md` | WorkBuddy 技能定义（核心系统提示词） |
| `manifest.yaml` | 技能元数据 |
| `expert/plugin.json` | WorkBuddy 专家定义（可直接导入） |
| `references/方法论手册.md` | 完整方法论（软问硬带/提问技巧/分析框架） |
| `references/提纲模板.md` | 标准化提纲输出模板 |
| `docs/使用说明书.html` | 暗色杂志风使用说明书（浏览器打开） |
| `docs/快速开始.md` | 5 分钟上手指南 |
| `访谈内容处理总结.md` | 完整工作流总结（从接单到交付） |
| `assets/logo.png` | 灵町品牌 logo |
| `CHANGELOG.md` | 版本更新日志 |
| `LICENSE.md` | 使用许可声明 |

---

## 安装方式

### 方式一：作为 Skill（技能包）安装

1. 将整个文件夹复制到 WorkBuddy 技能目录：
   ```
   ~/.workbuddy/skills/enterprise-ip-interview/
   ```
2. 确保目录结构包含 `SKILL.md` 和 `manifest.yaml`
3. 重启 WorkBuddy 或刷新技能列表
4. 在对话框输入「生成访谈提纲」即可触发

### 方式二：作为专家（Expert）安装

1. 打开 WorkBuddy → 专家 → 我的专家 → 创建
2. 将 `expert/plugin.json` 中的信息填入对应字段
3. 将 `plugin.json` 中的 `systemPrompt` 内容粘贴到系统提示词区域
4. 保存后即可通过专家中心一键召唤

### 方式三：企业后台分发

1. 将 `SKILL.md` + `manifest.yaml` + `references/` 打包为 `.zip`
2. 登录 WorkBuddy 企业管理后台 → AI资源管理 → Skill管理
3. 上传 Skill 包，配置分类和下发策略
4. 团队成员即可在客户端直接使用

---

## 使用流程

```
选择风格 → 提供嘉宾信息 → 联网搜索补充背景 → 自动生成完整提纲 → 发送给嘉宾确认
```

**风格选择：**
- **A. 原味犀利**：强势追问、直球提问，适合短视频、强传播
- **B. 温和深度**：共情引导、深度挖掘，适合品牌内容、嘉宾偏内敛

---

## 核心方法论

- **软问硬带**：用"你"替代"公司"，用"经历"替代"数据"，用"感受"替代"评价"
- **五要素**：定位 → 成长 → 专业 → 情绪 → 经验
- **反差标签**：身份反差 / 路径反差 / 认知反差 / 角色反差
- **合规红线**：不碰未公开数据、不评价他人、不涉及法律纠纷

详细方法论请阅读 `references/方法论手册.md`。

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
