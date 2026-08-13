# 更新日志

本文件记录仓库级变更（包索引、发布机制、基础设施）。各智能体包自身的变更见 `skills/<包名>/CHANGELOG.md`。

## v1.0.0 — 2026-08-13

### 新增

- 仓库初始化，公开上架两个智能体包：
  - `enterprise-100-questions`（灵町100问选题智能体）v1.0.0
  - `enterprise-ip-interview`（灵町企业IP访谈策划师）v1.0.0
- 引入 `scripts/build_release.py` 自动打包脚本（读 manifest 版本 → 打 zip → 生成 packages.json）
- 采用 CC BY-NC 4.0 许可（非商业使用，商业需授权）
