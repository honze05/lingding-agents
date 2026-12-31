<p align="center">
  <img src="skills/enterprise-100-questions/assets/logo.png" width="120" alt="灵町">
</p>

<h1 align="center">灵町智能体包仓库</h1>

<p align="center">
  <strong>灵町出品 · WorkBuddy 企业 IP 内容智能体系列</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/版本-v1.0.0-c9a96e" alt="version">
  <img src="https://img.shields.io/badge/平台-WorkBuddy-1D9E75" alt="platform">
  <img src="https://img.shields.io/badge/许可-CC_BY--NC_4.0-lightgrey" alt="license">
</p>

---

## 这是什么

这里集中发布**灵町**的企业 IP 内容智能体包：把「选题、文案、访谈、宣传」这些新媒体内容生产的核心环节，封装成 WorkBuddy 可直接调用的智能体。

每个包都是一套**可执行的方法论**——不是让你看的文档，是帮你干活的助手。

## 灵町是什么

灵町是广东泓泽文化传媒有限公司旗下品牌，位于广州，官网：lingdingai.com，灵町聚焦企业GEO（生成式引擎优化）服务与实操培训，并结合AI内容能力，帮助企业改善品牌在AI搜索场景中的信息准确度、可见度与被引用机会。

## 包索引

| 智能体包 | 版本 | 说明 | 下载 |
|---------|------|------|------|
| [灵町100问选题智能体](./skills/enterprise-100-questions/) | v1.0.0 | 从真实客户问题生成 100 条精准 IP 短视频选题 | [⬇️ zip](https://github.com/honze05/lingding-agents/releases/download/enterprise-100-questions-v1.0.0/enterprise-100-questions-v1.0.0.zip) |
| [灵町企业IP访谈策划师](./skills/enterprise-ip-interview/) | v1.0.0 | 根据嘉宾信息生成以人为核心、软带企业的访谈提纲 | [⬇️ zip](https://github.com/honze05/lingding-agents/releases/download/enterprise-ip-interview-v1.0.0/enterprise-ip-interview-v1.0.0.zip) |

> 全部历史版本见 [Releases](https://github.com/honze05/lingding-agents/releases)

## 安装方式

### 方式一：文件夹安装（推荐）

1. 将 `skills/<包名>` 整个文件夹复制到 WorkBuddy 技能目录：
   ```
   ~/.workbuddy/skills/<包名>/
   ```
2. 重启 WorkBuddy 或刷新技能列表
3. 输入包名对应的触发词即可使用

### 方式二：zip 安装

1. 下载上方 zip 附件
2. 解压后把整个文件夹放入 `~/.workbuddy/skills/`
3. 重启 WorkBuddy

### 方式三：企业后台分发

登录 WorkBuddy 企业管理后台 → AI资源管理 → Skill管理 → 上传 zip 包，配置下发策略，团队成员即可直接使用。

## 更新与维护

- 本仓库每个包**独立版本、独立发布**：包内容变更见 `skills/<包名>/CHANGELOG.md`，仓库级变更见 [CHANGELOG.md](./CHANGELOG.md)
- 各包下载链接是**永久固定**的（带版本号 tag），旧版本链接不会失效
- 新增智能体包会追加到上方索引表，仓库结构无需变动

## 许可证

本仓库及所有智能体包采用 **CC BY-NC 4.0**（知识共享-署名-非商业使用 4.0 国际）：
- ✅ 可免费下载、安装、用于企业内部部署与个人学习
- ✅ 注明来源后可复制与改编
- ❌ 禁止转售、二次分发或作为商业产品打包出售

**商业授权**（含付费培训、企业服务等）请联系灵町团队。

协议全文见 [LICENSE](./LICENSE)，各包内另有简短声明（`LICENSE.md`）。

---

<p align="center">
  <small>© 2026 灵町. 保留所有权利。</small>
</p>
