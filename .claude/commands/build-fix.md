---
name: build-fix
description: ビルドエラーやランタイムエラーを調査・修正する。エラーメッセージから根本原因を特定。
allowed-tools: Read, Glob, Grep, Bash, Edit, Write
---

# Build Error Resolver

ビルドエラーまたはランタイムエラーを解決してください。

## 手順

1. **エラー再現**: 引数にエラーメッセージがあれば解析、なければ以下を実行
   - Python: `python -m py_compile <file>` または ruff check
   - TypeScript: `npx tsc --noEmit`
   - ビルド: `npm run build`

2. **根本原因の特定**:
   - エラーメッセージからファイル名と行番号を抽出
   - スタックトレースを逆順に辿る
   - 依存関係の問題かコードの問題か判断

3. **修正の実施**:
   - 最小限の変更で修正
   - 副作用がないか確認
   - 修正後にビルドを再実行して確認

4. **報告**:
   - 原因の説明
   - 適用した修正内容
   - 再発防止の提案

エラー内容: $ARGUMENTS
