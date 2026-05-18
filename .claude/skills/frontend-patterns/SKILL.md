---
name: frontend-patterns
description: React/TypeScript フロントエンドの設計パターン。コンポーネント設計、API通信、Vite設定で適用。
allowed-tools: Read, Grep, Glob
---

# Frontend Patterns

## コンポーネント設計

### ファイル構成
```
src/
  components/     # 再利用可能なUIコンポーネント
  pages/          # ページコンポーネント
  hooks/          # カスタムフック
  utils/          # ユーティリティ関数
  types/          # 型定義
```

### コンポーネントテンプレート
```tsx
interface Props {
  title: string;
  onSubmit: (data: FormData) => void;
  isLoading?: boolean;
}

export const MyComponent: React.FC<Props> = ({ title, onSubmit, isLoading = false }) => {
  const [value, setValue] = useState("");

  const handleSubmit = useCallback(() => {
    onSubmit({ value });
  }, [value, onSubmit]);

  return (
    <div>
      <h2>{title}</h2>
      <button onClick={handleSubmit} disabled={isLoading}>
        {isLoading ? "処理中..." : "送信"}
      </button>
    </div>
  );
};
```

## API通信

### fetchラッパー
```typescript
const apiCall = async <T>(url: string, options?: RequestInit): Promise<T> => {
  const response = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!response.ok) throw new Error(`API Error: ${response.status}`);
  return response.json();
};
```

### ローディング・エラー状態
```typescript
const [data, setData] = useState<Data | null>(null);
const [error, setError] = useState<string | null>(null);
const [isLoading, setIsLoading] = useState(false);
```

## Vite設定の注意点

- `npm run dev` と `npm run preview` で `publicDir` の挙動が異なる
- 本番同等の確認: `npm run build && npm run preview`
- `config.json` は `public/` に配置 → ビルド後 `dist/` にコピーされる
