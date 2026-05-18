---
name: security
description: セキュリティに関する厳守ルール
---

# Security Rules

## 絶対禁止

- APIキー、トークン、パスワードをソースコードにハードコードしない
- `.env` ファイルをコミットしない
- `eval()`, `exec()` を使わない (autogen FunctionTool内のテンプレートは例外)
- ユーザー入力をサニタイズせずにSQL、HTML、シェルコマンドに埋め込まない

## 必須対応

- 秘密情報は環境変数または設定ファイル経由で取得する
- 外部URLへのリクエストにはSSL検証を有効にする (`verify=True` または CA証明書指定)
- CORS設定は必要最小限のオリジンのみ許可する
- ログに秘密情報 (トークン、パスワード) を出力しない。マスクする

## レビュー時の確認

コードを書く際・レビューする際に以下を確認:
1. `api_key`, `token`, `secret`, `password` を含む文字列リテラルがないか
2. `requests.get/post` に `verify=False` がないか
3. f-string でユーザー入力をSQLに埋め込んでいないか
