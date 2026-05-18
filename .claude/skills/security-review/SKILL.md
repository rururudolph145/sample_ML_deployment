---
name: security-review
description: OWASP Top 10 に基づくセキュリティレビューチェックリスト。コードレビュー、デプロイ前チェックで適用。
allowed-tools: Read, Grep, Glob
---

# Security Review Checklist

## OWASP Top 10 チェック

### A01: アクセス制御の不備
- [ ] 認証が必要なエンドポイントに認証チェックがあるか
- [ ] ユーザーが他人のリソースにアクセスできないか
- [ ] Keycloak トークン検証が正しく実装されているか

### A02: 暗号化の失敗
- [ ] SSL/TLS が有効か (`verify=True` or CA証明書指定)
- [ ] パスワードが平文で保存されていないか
- [ ] 秘密情報がログに出力されていないか

### A03: インジェクション
- [ ] SQL: パラメータ化クエリを使用しているか
- [ ] XSS: ユーザー入力がエスケープされているか
- [ ] コマンドインジェクション: subprocess に shell=True を使っていないか

### A04: 安全でない設計
- [ ] 入力バリデーションが適切か (Pydantic Field)
- [ ] レート制限が設定されているか
- [ ] エラーメッセージに内部情報が漏洩していないか

### A05: セキュリティの設定ミス
- [ ] CORS が最小限のオリジンに制限されているか
- [ ] デバッグモードが本番で無効か
- [ ] デフォルトの認証情報が使われていないか

## 検索パターン

```bash
# ハードコードされた秘密情報
grep -rn "api_key\|token\|secret\|password" --include="*.py" --include="*.ts"

# 安全でない外部通信
grep -rn "verify=False" --include="*.py"

# eval/exec の使用
grep -rn "eval(\|exec(" --include="*.py"
```
