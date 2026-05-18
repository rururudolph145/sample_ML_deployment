---
name: coding-style
description: コーディングスタイルの統一ルール
---

# Coding Style Rules

## 基本原則

- **KISS**: 最もシンプルな実装を選ぶ
- **YAGNI**: 今必要ないものは作らない
- **DRY**: 3回以上の重複で初めて共通化を検討する (2回は許容)

## Python

- ruff に従う (line-length=88)
- 関数は50行以内を目安にする
- ネストは3階層以内。深い場合は早期リターンで平坦化
- コメントは「なぜ」を書く。「何を」はコードで表現する
- docstringは公開APIにのみ必須

## TypeScript

- ESLint設定に従う
- `any` の使用は禁止。型がわからない場合は `unknown` を使う
- コンポーネントのpropsは interface で定義する

## 命名規則

| 対象 | Python | TypeScript |
|------|--------|-----------|
| 変数・関数 | snake_case | camelCase |
| クラス | PascalCase | PascalCase |
| 定数 | UPPER_SNAKE | UPPER_SNAKE |
| ファイル | snake_case.py | PascalCase.tsx / camelCase.ts |

## Git

- コミットメッセージは日本語OK
- 絵文字プレフィックス推奨: `✨新機能`, `🐛バグ修正`, `♻️リファクタ`, `📝ドキュメント`, `💚CI/CD`
