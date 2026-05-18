# Claude Code 設定 — da-invention-award-review

## プロジェクト概要

AGC グループの発明報奨制度における**登録時報奨のランク評価ツール/システムの構築**を目的とする **POC (概念実証)** プロジェクト。

📚 **詳細ドキュメントは [`docs/`](../docs/) に集約**:
- [01_overview.md](../docs/01_overview.md) — プロジェクト概要・関係者・精度サマリ
- [02_architecture.md](../docs/02_architecture.md) — システム全体図とデータフロー
- [03_setup.md](../docs/03_setup.md) — セットアップ手順
- [04_usage.md](../docs/04_usage.md) — 動かし方
- [05_audit_mode.md](../docs/05_audit_mode.md) — 監査モードの詳細
- [06_api_reference.md](../docs/06_api_reference.md) — API 仕様
- [07_scripts.md](../docs/07_scripts.md) — スクリプト一覧
- [08_evaluation_accuracy.md](../docs/08_evaluation_accuracy.md) — 評価精度 (一致率 90%)
- [09_troubleshooting.md](../docs/09_troubleshooting.md) — トラブルシュート
- [10_development.md](../docs/10_development.md) — 開発ガイド
- [11_changelog.md](../docs/11_changelog.md) — 実装履歴

### 背景 (発端の会議メモより)
リポジトリルートの `会議メモ` ファイル参照 (機密のため `.gitignore` 除外)。

- 発明報奨制度の評価プロセスは知財担当者と事業部・開発担当者の協議で進められるが、特に質基準①（ポートフォリオ中核特許）や他社影響度の判断は**属人化**しており、証拠収集や判断基準の曖昧さが課題
- 評価の妥当性・客観性を高めるため、**AI/データベース活用**を検討
- まず POC として実現可能性を検証し、役立つ範囲や課題を明らかにする方針が合意済み (費用・期限は現時点で重視せず、進められる範囲で試行)

### 関係者
| 氏名 | 所属/役割 (推定) |
|---|---|
| 寺尾 | 知財部側 — 基準書/Excel を提供する側 |
| 海老原 | 知財部側 |
| 小杉 | POC 推進担当 — 進捗を関係者に報告 |
| **濱家 (masato.hamaie)** | 開発担当 — このリポジトリのオーナー、POC 実装側 |

### 目指す成果物
登録特許に対して **「発明の質」(大/小)** と **「他社への影響度」(大/中/小)** を評価し、S/A/B/C ランクを判定するためのツール (またはその支援機構) を作成する。

**メイン機能 = 監査モード**、独立評価モードはサンプル位置付け。

1. **監査モード** (`/api/audits`、**メイン**) — Excel 申請者の主張を AI が検証。**質監査 (Q1-Q5) と影響度監査 (IL1-IL8 + IM1-IM9) を 2 つの LLM 呼出として並列実行** (asyncio.gather) し、各基準ごとに agree/disagree/uncertain + 根拠 + 申請文中の URL + **登録番号 + 国コード (c33/c14) から自動生成した Google Patents URL** (例: `https://patents.google.com/patent/JP7589757B2/ja`) を並列 fetch して証拠化。**総合ランクは Python 側で機械的算出** (各監査の `ai_thinks_applies` → derive → `rank_matrix.lookup`)。プロンプトには各基準の **判定タイプ (evidence_required / quantitative / qualitative)** と **過去 ◎ 事例の判断理由** (`data/cache/examples.json`) を同梱
2. **独立評価モード** (`/api/evaluations`、**サンプル**) — AI が過去評価ラベルを見ずに独立判定する参考実装

### AI 活用の方向性 (会議で合意)
1. **基準書を LLM に読み込ませ、提出された証拠や理由が基準に合致しているか自動判定**
2. AI によるファクトチェック・妥当性評価
3. Web 検索 / 特許データベース連携（事業部ヒアリングが必要なケースは引き続き人手）

### 段階的アプローチ
- **証拠が明確な項目から自動化** (例: プレスリリースの有無、学会表彰、査読論文掲載)
- 曖昧な項目 (基準1: ポートフォリオ中核、基準5: 事業部合意の重要発明など) は AI 化難易度が高く、人手判断と組合せる前提
- まず POC で「どこまでできそうか」を見極め、関係者に報告するのが目下のマイルストン

### データソースの位置付け
| パス | 役割 | Git 管理 |
|---|---|---|
| `sources/報奨基準書(Ver11)修正履歴無(20250128).pdf` | **判断基準** (Ver1.1, 2025-01-28 改訂)。評価の根拠規定書。詳細はメモリ `project-houshou-overview` 系列に保管 | 除外 |
| `sources/2024年下期2025年上期登録評価（提出用） 全T .xlsx` | **過去の評価実績データ**。2024年下期〜2025年上期に人手で評価された複数の登録特許とそのランク評価結果が記載されている。教師データ/参照データ的位置付けで、ツール設計・検証・基準解釈の補正に用いる | 除外 |
| `会議メモ` (リポジトリルート) | **背景文脈**。POC の発端会議の議事メモ | 除外 |

### 評価軸まとめ
- **発明の質**: 大/小。5基準 (基準1〜5) のいずれか該当で「大」
- **他社への影響度**: 大/中/小。基準大1〜8、基準中1〜9 で判定
- 2軸の組合せから **S / A / B / C** を決定 (発明報奨金支払細則 別紙1)

詳細はメモリ参照 (`MEMORY.md` → `project-houshou-overview` / `project-houshou-shitsu` / `project-houshou-eikyoudo` / `project-houshou-appendix`)。

## 技術スタック

### バックエンド
- Python 3.12（`.python-version` 参照）
- パッケージ管理: **uv**（`pyproject.toml` + `uv.lock`）
- Webフレームワーク: **FastAPI** + uvicorn
- LLM 連携: **OpenAI SDK** を `base_url` 上書きで AGC 社内 LLM プロキシ（OpenAI 互換 Chat Completions API、モデル `gpt-5.4-mini`）に接続。接続情報は `.env` 経由（コミット禁止）。`httpx.AsyncClient(verify=certs/combined_ca.pem)` で AGC CA bundle を注入
- Web 取得: **httpx + BeautifulSoup4 + html2text + lxml** で申請文中の URL を並列 fetch し、HTML→テキスト化して監査プロンプトに同梱（最大8000文字/件、リダイレクト追従、20秒タイムアウト）
- データ層: Pydantic v2 + pydantic-settings、openpyxl（Excel）、loguru（ログ）、tenacity（リトライ）、httpx
- リンタ/フォーマッタ: **ruff**（target-version=py312, line-length=88）
- 型チェック: mypy（strict 寄り、pydantic.mypy プラグイン有効）
- テスト: pytest + pytest-cov（カバレッジ 80% 目標）+ pytest-asyncio + pytest-mock + pytest-httpx
- pre-commit hook 設定済み（ruff / mypy / 各種フック）

### フロントエンド
- Vite + React + TypeScript（@tanstack/react-query / react-router-dom 採用、UI フレームワークは入れず CSS Modules + 単一 styles.css で最小化）
- 開発時は `vite.config.ts` の `/api` プロキシで `http://127.0.0.1:8000` に転送（CORS 回避）
- ページ構成: 一覧 (`/`) / 詳細 (`/records/:recordNo` — 監査タブ ↔ 独立評価タブ) / 基準書閲覧 (`/criteria`)
- 詳細ページの監査タブで申請者主張 vs AI 検証を基準ごとに可視化、fetched URL 一覧も表示

### 文書・運用
- README, CONTRIBUTING は日本語+英語
- コミットメッセージは **絵文字 + 日本語** の慣習（既存コミット例: `🔧 fix(k8s): ...`、`⏪ revert: ...`、`📝 docs(claude): ...`）

### Claude Behavior
- Respond in the same language used by the developer in the current prompt. Keep code snippets universal.

## ディレクトリ構成

```
da-invention-award-review/
├── .claude/                  # Claude Code 設定
├── .devcontainer/            # 開発用 DevContainer (リポジトリ特有化済み)
├── .gitlab/, .gitlab-ci.yml  # GitLab CI 設定 (現在 workflow.rules で一時停止中)
├── .vscode/                  # VSCode 設定
├── app/                      # FastAPI バックエンド (Python パッケージ)
│   ├── main.py               # FastAPI エントリ、CORS, /api/health
│   ├── config.py             # pydantic-settings (.env 読込)
│   ├── api/                  # ルーター層 (フェーズ 1 以降)
│   ├── domain/               # 純粋データ層 (Pydantic / Enum、criterion_meta で判定タイプを定義)
│   ├── services/             # ユースケース層 (excel/criteria loader、独立評価サンプル系、audit_*_split 並列監査、example_loader、web_fetcher)
│   ├── core/                 # 横断ユーティリティ
│   └── prompts/              # LLM プロンプト雛形 (audit_quality_intro / audit_impact_intro 専門化済み、独立評価系 system_intro はサンプル)
├── certs/                    # CA bundle (combined_ca.pem に AGC GLOBAL Root + Zscaler Root を統合済み、Git tracked)
├── frontend/                 # Vite + React + TS UI (一覧/詳細/評価実行/基準書閲覧)
│   ├── package.json
│   ├── vite.config.ts        # /api → http://127.0.0.1:8000 プロキシ
│   └── src/{api,components,pages,types,...}
├── data/                     # ローカル一時データ (Git除外、評価結果 JSON / キャッシュ)
├── tests/                    # pytest (app/ ミラー構成)
│   ├── conftest.py
│   ├── fixtures/
│   ├── api/ , domain/ , services/
├── scripts/                  # CI/ビルド用シェル
├── scripts/extract_examples.py # 過去 ◎ 事例を data/cache/examples.json に抽出
├── scripts/sample_audit.py   # 過去ランク S/A/B/C をバランスサンプリングで監査実行
├── scripts/run_goldenset.py  # 271 件一括監査 → 一致率 / Confusion matrix / disagree.json
├── sources/                  # 評価対象データ (Git除外、PDF基準書 + Excel評価データ)
├── 会議メモ                  # POC 発端会議メモ (Git除外)
├── README.md
├── CONTRIBUTING.md
├── pyproject.toml
└── uv.lock
```

ディレクトリ依存方向: `api/` → `services/` → `domain/`（一方向）。`domain/` は外部 SDK に依存しない。

## コミット運用ルール (重要)

**あらゆる commit の前に `.claude/claude.md` を見直し、整合させてから commit すること。**

### 具体的な運用
1. commit を作る直前に `.claude/claude.md` の内容を読み、その commit で変わる事実 (プロジェクト目的、データ解釈、ディレクトリ構成、技術スタック、運用ルール等) と整合しているか確認する
2. 不整合・古い記述・抜けがあれば `.claude/claude.md` を更新する
3. 更新が発生した場合、`.claude/claude.md` の変更を **同じ commit に含める** (別 commit に分けない)
4. typo 修正・フォーマットだけの変更でも上記チェックは省略しない
5. チェック結果として更新不要だった場合、commit メッセージや報告に「claude.md の見直し: 更新不要」と明記する

### なぜ
このリポジトリの仕様・解釈は **コードだけでなく `.claude/claude.md` を含めて記述される**前提で運用する。Claude Code セッションは `.claude/claude.md` を最初に読み込むため、ここが古いと以降のすべての判断がズレる。整合を都度担保することで、長期間にわたる業務理解の劣化を防ぐ。

## 禁止事項

### サーバー・プロセス管理
- **絶対に実行しないこと**: `pkill`, `kill -9` でプロセスを強制終了 - VSCode接続等が切断される可能性
- サーバーの再起動はユーザーに依頼すること

### セキュリティ・機密
- APIキー、トークン、パスワードをソースコードにハードコードしない
- `.env` ファイルをコミットしない、内容を読まない・書かない
- ログに秘密情報を出力しない
- **`sources/` 以下の特許評価データは AGC 社内機密**: 内容を会話に大量に転載しない／外部サービスに送らない／コミットしない

## よく使うコマンド

### Python (uv)
```bash
uv sync                                                       # 依存関係インストール
uv run pytest -v                                              # テスト実行（カバレッジ 80% 必達）
uv run pytest --cov=app --cov-report=term-missing             # 詳細カバレッジ
uv run ruff check . && uv run ruff format .                   # lint + fmt
uv run mypy app                                               # 型チェック
```

### バックエンド起動
```bash
uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
curl http://127.0.0.1:8000/api/health                                       # ヘルスチェック
curl http://127.0.0.1:8000/api/records | jq '.total'                        # 全件数
curl http://127.0.0.1:8000/api/criteria | jq '.quality | length'            # 基準数 (5/8/9 で完成)
curl -X POST http://127.0.0.1:8000/api/uploads -F "file=@new.xlsx" | jq    # 新規 Excel 追加 (RecordIndex rebuild)
curl -X POST http://127.0.0.1:8000/api/evaluations/<NO> | jq               # 独立評価 (15-20s)
curl -X POST http://127.0.0.1:8000/api/audits/<NO> | jq                    # 監査 (申請者の主張を検証、URL fetch あり、20-30s)
curl -X POST http://127.0.0.1:8000/api/exports -H "Content-Type: application/json" -d '{}' -o audit_export.xlsx  # 監査結果を別 Excel に出力
# Swagger UI: http://127.0.0.1:8000/api/docs
```

### フロントエンド起動
```bash
cd frontend
npm ci
npm run dev                                                    # http://localhost:5173
npm run build                                                  # 型チェック + 本番ビルド
```

### pre-commit
```bash
uv run pre-commit run --all-files                              # = scripts/lint.sh と等価
```

### PDF / Excel 操作（補助）
```bash
pdftotext -layout sources/<file>.pdf <out>.txt                 # PDF → テキスト
uv run python -c "import openpyxl; wb=openpyxl.load_workbook('sources/<file>.xlsx', read_only=True); print(wb.sheetnames)"
```

## スラッシュコマンド

| コマンド | 用途 |
|---------|------|
| `/plan` | 実装計画の立案 |
| `/code-review` | コードレビュー |
| `/build-fix` | ビルドエラーの解決 |
| `/log-analyze` | ログ解析 |
| `/refactor` | リファクタリング |
| `/test` | テスト生成・実行 |
| `/tdd` | テスト駆動開発 |
| `/deploy-check` | デプロイ前チェック |

## 環境固有の注意事項

- 開発標準テンプレート（`agctanuki.agc.jp/data_analysis/da_devtemplate`）から派生。`project_name/` ディレクトリは `app/` に置換済み、テンプレ由来の `# TODO: Change` は解消済み
- DevContainer は AGC 社内ネットワーク（プロキシ `agcproxy.agc.jp:7080`、AGC Root CA）前提
- LLM 接続情報（`LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL` 等）は `.env`（Git 除外）でのみ管理。`.env.sample` にはキー名と空値のみ
- 実 LLM 呼び出しは AGC 社内 LLM プロキシ (`llm.kong-eks.agc.jp`) を経由するため、AGC CA bundle が必要。リポジトリ内 `certs/combined_ca.pem` (Git tracked、AGC GLOBAL Root + Zscaler Root + パブリック CA 集約) を `httpx.AsyncClient(verify=...)` 経由で `openai` SDK / web_fetcher に注入し、サンドボックスからも社内環境からも SSL 検証を通せる。`.env` の `SSL_CA_CERT` で差し替え可。Zscaler 経由の TLS inspection を通る社内環境でも証明書エラーなし
- GitLab CI は `.gitlab-ci.yml` 先頭の `workflow.rules: [{when: never}]` で一時停止中。再開時はこのブロックを削除
- GitLab MR 先の変更が必要（README 参照）

## メモリ参照

主要な業務知識は `~/.claude/projects/-home-ubuntu-dev-patent-evaluations-da-invention-award-review/memory/` に保管。`MEMORY.md` 経由でインデックス参照。
