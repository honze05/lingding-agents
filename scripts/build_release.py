#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_release.py — 灵町智能体包自动打包脚本

读取 skills/*/manifest.yaml 中的 name/version（正则解析，无第三方依赖），
将每个包目录打成 zip（zip 根 = 包内容根，SKILL.md 直接位于 zip 根，
符合 WorkBuddy 安装要求），输出到 dist/，并生成 packages.json 索引。

用法：
    python scripts/build_release.py [--owner <github用户名>]

--owner 用于生成 download_url（默认占位 <owner>，发布后统一替换）。
"""
import argparse
import datetime
import json
import os
import re
import shutil
import sys
import zipfile
from pathlib import Path

REPO_NAME = "lingding-agents"
ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
DIST_DIR = ROOT / "dist"
PACKAGES_JSON = ROOT / "packages.json"

# 打包时排除的文件/目录
EXCLUDE_NAMES = {
    "__MACOSX", "__pycache__", ".git", ".svn", ".idea", ".vscode",
}
EXCLUDE_SUFFIXES = (".pyc", ".pyo")
EXCLUDE_EXACT = {".DS_Store", "Thumbs.db", "desktop.ini"}


def parse_manifest(manifest_path: Path) -> dict:
    """正则解析 manifest.yaml 的 name/version/description，避免引入 PyYAML。"""
    text = manifest_path.read_text(encoding="utf-8")
    name = re.search(r"^name:\s*([^\s#]+)", text, re.M)
    version = re.search(r"^version:\s*([^\s#]+)", text, re.M)
    description = re.search(r'^description:\s*"?([^"\n]+)"?\s*$', text, re.M)
    if not name or not version:
        raise ValueError(f"manifest 缺少 name/version: {manifest_path}")
    desc = description.group(1).strip() if description else ""
    return {"name": name.group(1).strip(), "version": version.group(1).strip(), "description": desc}


def should_exclude(rel_path: Path) -> bool:
    """判断相对路径是否应排除。"""
    for part in rel_path.parts:
        if part in EXCLUDE_NAMES or part.startswith(".") or part in EXCLUDE_EXACT:
            return True
    if rel_path.suffix in EXCLUDE_SUFFIXES:
        return True
    return False


def zip_package(skill_dir: Path, name: str, version: str) -> Path:
    """打包 skills/<name>/ 目录内容到 dist/<name>-v<version>.zip（zip 根=内容根）。"""
    zip_path = DIST_DIR / f"{name}-v{version}.zip"
    count = 0
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(skill_dir.rglob("*")):
            rel = file_path.relative_to(skill_dir)
            if should_exclude(rel):
                continue
            if file_path.is_file():
                zf.write(file_path, arcname=rel.as_posix())
                count += 1
    return zip_path, count


def verify_zip(zip_path: Path) -> None:
    """校验 zip 首层必须含 SKILL.md 与 manifest.yaml。"""
    with zipfile.ZipFile(zip_path) as zf:
        top = {Path(n).parts[0] for n in zf.namelist()}
    missing = [f for f in ("SKILL.md", "manifest.yaml") if f not in top]
    if missing:
        raise ValueError(f"{zip_path.name} 缺少顶层文件: {missing}")


def main() -> int:
    parser = argparse.ArgumentParser(description="灵町智能体包打包脚本")
    parser.add_argument("--owner", default="<owner>", help="GitHub 用户名（生成下载链接用）")
    args = parser.parse_args()

    # 幂等重建 dist/
    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir(parents=True)

    if not SKILLS_DIR.is_dir():
        print(f"未找到 {SKILLS_DIR}")
        return 1

    packages = []
    for manifest_path in sorted(SKILLS_DIR.glob("*/manifest.yaml")):
        skill_dir = manifest_path.parent
        meta = parse_manifest(manifest_path)
        name, version = meta["name"], meta["version"]
        zip_path, count = zip_package(skill_dir, name, version)
        verify_zip(zip_path)
        tag = f"{name}-v{version}"
        entry = {
            "name": name,
            "version": version,
            "description": meta["description"],
            "zip": zip_path.name,
            "tag": tag,
            "download_url": (
                f"https://github.com/{args.owner}/{REPO_NAME}/releases/download/"
                f"{tag}/{zip_path.name}"
            ),
        }
        packages.append(entry)
        print(f"✅ {name} v{version} -> {zip_path.name} ({count} files)")

    packages_json = {
        "updated_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "repository": REPO_NAME,
        "packages": packages,
    }
    PACKAGES_JSON.write_text(
        json.dumps(packages_json, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"\n📦 共打包 {len(packages)} 个包")
    print(f"🗂 索引已生成: {PACKAGES_JSON}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
