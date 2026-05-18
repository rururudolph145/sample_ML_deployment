---
name: git-workflow
description: Git ワークフローとブランチ戦略
---

# Git Workflow Rules

## ブランチ戦略

- `main` - 本番環境。直接pushしない
- `feature/*` or `bug_fix_*` - 機能開発・バグ修正ブランチ
- マージは GitLab/GitHub のマージリクエスト経由

## コミット

- 1コミット = 1つの論理的変更
- コミット前に `git diff --cached` で意図しない変更がないか確認
- `.env`, 秘密情報, 大きなバイナリをコミットしない

## 禁止操作

- `git push --force` to main/master
- `git reset --hard` (データ損失のリスク)
- `git rebase` on shared branches

## マージコンフリクト

- コンフリクトは手動で解決し、両方の変更の意図を理解してからマージ
- 自動マージに頼らず、結果を確認する
