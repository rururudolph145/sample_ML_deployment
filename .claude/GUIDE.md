# .claude 設定ガイド

## ディレクトリ全体像

```
.claude/
├── claude.md                          # Claudeへの指示書 (最初に読まれる)
├── settings.json                      # モデル・権限・hooks設定
├── GUIDE.md                           # このファイル
│
├── agents/                            # サブエージェント定義
│   ├── planner.md                     #   実装計画の立案
│   ├── code-reviewer.md               #   コード品質レビュー
│   └── security-reviewer.md           #   セキュリティ脆弱性レビュー
│
├── commands/                          # スラッシュコマンド (/xxx で呼び出し)
│   ├── plan.md                        #   /plan - 実装計画
│   ├── code-review.md                 #   /code-review - コードレビュー
│   ├── build-fix.md                   #   /build-fix - ビルドエラー修正
│   ├── log-analyze.md                 #   /log-analyze - ログ解析
│   ├── refactor.md                    #   /refactor - リファクタリング
│   ├── test.md                        #   /test - テスト生成・実行
│   ├── tdd.md                         #   /tdd - テスト駆動開発
│   └── deploy-check.md               #   /deploy-check - デプロイ前チェック
│
├── rules/                             # 常時適用されるルール (自動読み込み)
│   ├── coding-style.md                #   コーディングスタイル (KISS/YAGNI/DRY)
│   ├── security.md                    #   セキュリティルール
│   ├── testing.md                     #   テスト戦略 (pytest, AAA, TDD)
│   ├── git-workflow.md                #   Git運用ルール
│   ├── performance.md                 #   パフォーマンスルール
│   └── agents.md                      #   サブエージェント運用ルール
│
└── skills/                            # 自動発動スキル (条件マッチで適用)
    ├── api-patterns/SKILL.md          #   FastAPI設計パターン
    ├── coding-standards/SKILL.md      #   コーディング規約
    ├── frontend-patterns/SKILL.md     #   React/TypeScript パターン
    └── security-review/SKILL.md       #   OWASPセキュリティチェック
```

---

## 各コンポーネントの役割

### 1. `claude.md` - 指示書
**いつ読まれるか**: 会話開始時に必ず読み込まれる
**役割**: Claudeに「このプロジェクトで何をすべきか・してはいけないか」を伝える

現在の内容:
- 禁止事項 (プロセスkill禁止、秘密情報ハードコード禁止)
- よく使うコマンド集 (Python/TypeScript/テスト)
- 使えるスラッシュコマンド一覧

**カスタマイズ**: 新プロジェクトではファイル末尾に技術スタックやディレクトリ構成を追記する

### 2. `settings.json` - 実行環境設定
**いつ読まれるか**: Claude Code起動時に自動適用

| 設定 | 内容 |
|------|------|
| `model` | `claude-opus-4-7` (全セッションでOpus使用) |
| `permissions.allow` | 確認なしで実行可能なコマンド (uv, ruff, git status等) |
| `permissions.deny` | 絶対に実行しないコマンド (sudo, force push, .env読み書き) |
| `permissions.ask` | 実行前に確認を求めるコマンド (rm, git push, git merge等) |
| `hooks.PreToolUse` | ファイル編集前: mainブランチで編集しようとしたら警告 |
| `hooks.PostToolUse` | ファイル編集後: .pyファイルに自動で `ruff check --fix` 実行 |

**権限の3段階**:
```
allow  → 無条件で実行 (安全なコマンド)
ask    → 毎回ユーザーに確認 (リスクのあるコマンド)
deny   → 絶対に実行しない (危険なコマンド)
```

### 3. `agents/` - サブエージェント
**いつ使われるか**: Claudeが自動判断、またはユーザーが明示的に指示した時

| Agent | Model | 用途 |
|-------|-------|------|
| `planner` | opus | 実装前の設計・影響範囲分析 |
| `code-reviewer` | opus | コード品質・SOLID原則チェック |
| `security-reviewer` | opus | 脆弱性検出 (OWASP観点) |

サブエージェントはメインの会話を汚さずに、独立した調査・分析を行う。
結果のサマリーだけがメインの会話に返される。

### 4. `commands/` - スラッシュコマンド
**いつ使われるか**: ユーザーが `/xxx` と入力した時

各コマンドには:
- `allowed-tools`: そのコマンドが使えるツール
- 手順書: Claudeが従うステップバイステップの手順
- 出力フォーマット: 結果の表示形式

### 5. `rules/` - 常時適用ルール
**いつ読まれるか**: 全ての会話で自動的に適用される (commands/skillsと違い常に有効)

| ルール | 内容 |
|--------|------|
| `coding-style.md` | KISS/YAGNI/DRY、命名規則、関数50行以内、ネスト3階層以内 |
| `security.md` | ハードコード禁止、eval禁止、SSL検証必須 |
| `testing.md` | pytest、AAA パターン、カバレッジ80%以上 |
| `git-workflow.md` | ブランチ戦略、force push禁止、コンフリクト解決方針 |
| `performance.md` | LLM APIタイムアウト、asyncio.gather、レート制限対応 |
| `agents.md` | サブエージェントの使い分け、並列実行の方針 |

### 6. `skills/` - 自動発動スキル
**いつ使われるか**: Claudeが関連するタスクを検知した時に自動適用

| スキル | 発動条件 |
|--------|----------|
| `api-patterns` | FastAPIエンドポイント設計・非同期処理時 |
| `coding-standards` | コード作成・レビュー・リファクタリング時 |
| `frontend-patterns` | React/TypeScriptコンポーネント設計時 |
| `security-review` | コードレビュー・デプロイ前チェック時 |

---

## 実際の利用フロー

### フロー1: 新機能の実装

```
1. /plan 新しいAPI認証エンドポイントを追加したい
   → planner エージェントが影響範囲と実装ステップを提示

2. Claudeに実装を依頼
   → rules/coding-style.md, rules/security.md が自動適用
   → skills/api-patterns が FastAPI パターンを適用
   → hooks が .py 編集後に自動で ruff check --fix

3. /test
   → テストを自動生成 (pytest, AAA パターン)
   → rules/testing.md のカバレッジ基準を適用

4. /code-review
   → code-reviewer エージェントが品質チェック

5. /deploy-check
   → デプロイ前の最終確認
```

### フロー2: バグ修正

```
1. /build-fix エラーメッセージをペースト
   → エラーの根本原因を特定し修正

2. /test run
   → 既存テストが通ることを確認

3. /code-review
   → 修正内容のレビュー
```

### フロー3: リファクタリング

```
1. /refactor path/to/file.py
   → デッドコード削除、関数分割、命名改善の計画を提示
   → ユーザー承認後に実施

2. /test run
   → リファクタリング後もテストが通ることを確認
```

### フロー4: TDD で新機能

```
1. /tdd ユーザー認証のバリデーション関数
   → RED: 失敗するテストを先に作成
   → GREEN: テストが通る最小限の実装
   → REFACTOR: コード改善
```

### フロー5: ログ調査

```
1. /log-analyze /var/log/app/error.log
   → エラーパターン分類、頻度カウント、根本原因推定
```

---

## 新プロジェクトへのセットアップ手順

### Step 1: テンプレートをコピー
```bash
cp -r /path/to/example/.claude /path/to/new-project/.claude
```

### Step 2: claude.md にプロジェクト固有情報を追記
```markdown
## プロジェクト固有

### 技術スタック
- Backend: FastAPI + PostgreSQL
- Frontend: React + Vite
- Deploy: Docker Compose

### ディレクトリ構成
(プロジェクトの構造を記述)

### 固有コマンド
(ビルド方法や起動方法を記述)
```

### Step 3: settings.json をプロジェクトに合わせて調整 (任意)
- 追加の allow/deny が必要な場合のみ変更
- hooks のカスタマイズ (例: TypeScript の場合は eslint --fix を追加)

---

## グローバル設定 vs プロジェクト設定

| 配置場所 | スコープ | 用途 |
|----------|---------|------|
| `~/.claude/` | 全プロジェクト共通 | 基本ルール・権限・エージェント |
| `プロジェクト/.claude/` | そのプロジェクトのみ | プロジェクト固有の claude.md や追加ルール |

**推奨**: このテンプレートを `~/.claude/` にコピーして基盤とし、
各プロジェクトの `.claude/claude.md` にプロジェクト固有情報だけ書く。

```bash
# グローバルにコピー (基盤)
cp -r example/.claude/* ~/.claude/

# 各プロジェクトには claude.md だけ置く
echo "# MyProject\n## 技術スタック\n..." > /path/to/project/.claude/claude.md
```
