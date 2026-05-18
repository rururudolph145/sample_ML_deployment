---
name: deploy-check
description: デプロイ前のチェックリスト。コード品質、設定、セキュリティを確認。
allowed-tools: Read, Glob, Grep, Bash
---

# Pre-Deployment Checklist

デプロイ前の確認を実施してください。

## チェック項目

### 1. コード品質
```bash
# Pythonリント
ruff check .
# TypeScript型チェック (フロントエンドがある場合)
npx tsc --noEmit
# フロントエンドビルド (フロントエンドがある場合)
npm run build
```

### 2. Git状態
- [ ] 意図しない変更がステージされていないか (`git status`)
- [ ] .env, credentials, secret が含まれていないか
- [ ] 大きなバイナリファイルが含まれていないか
- [ ] デバッグ用のprint/console.logが残っていないか

### 3. 設定ファイル
- [ ] 環境変数の設定が適切か
- [ ] API エンドポイントの設定が正しいか
- [ ] リソース制限 (K8s manifests等) が適切か

### 4. セキュリティ
- [ ] ハードコードされたAPIキー・トークンがないか
- [ ] CORS設定が適切か
- [ ] 認証・認可のバイパスがないか
- [ ] `verify=False` が使われていないか

### 5. テスト
- [ ] 全テストが通るか
- [ ] カバレッジが基準を満たしているか

## 出力

各項目のPass/Fail を報告し、Failがあれば修正方法を提案。
