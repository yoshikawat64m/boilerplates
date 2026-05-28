
## 構成

```
apps/
  api.py        # FastAPI adapter. invoice facade のみを呼び出す
  task.py       # Celery adapter. ocr worker facade のみを呼び出す
invoice/
  facade/
    api.py             # apps/api.py から呼ばれる入口
    task.py            # apps/task.py から呼ばれる入口
    internal.py        # 他 module から同期的に呼ばれる入口
    event_receiver.py  # 他 module のイベントを受け取る入口
  domain/       # Invoice entity, repository IF, module外呼び出し IF
  usecase/      # invoice の application service
  infrastructure/
    database.py      # invoice module 専用 Engine / Session
    ocr_client.py    # 親 invoice から子 ocr.facade.internal を呼ぶ adapter
ocr/
  facade/
    api.py             # apps/api.py から呼ばれる入口
    task.py            # apps/task.py から呼ばれる入口
    internal.py        # 他 module から同期的に呼ばれる入口
    event_receiver.py  # 他 module のイベントを受け取る入口
  core/         # OcrJob, OcrResult, ocr 側で定義する dispatch IF
  usecase/      # OCR enqueue / OCR実行
  infrastructure/
    database.py            # ocr module 専用 Engine / Session
    invoice_dispatcher.py  # ocr 側 IF の実装。invoice.facade.event_receiver を呼ぶ
shared/
  config.py
  sqlalchemy.py
```

## 技術スタック

- api: rest api(fast api)
- task: celery + redis
- db: mysql (sqlalchemy)

## セットアップ

```bash
cd modular_monolith/py
cp .env.example .env
docker compose up -d mysql redis
uv sync --extra dev
uv run python scripts/init_db.py
```

## 起動

API:

```bash
uv run uvicorn apps.api:app --reload
```

Worker:

```bash
uv run celery -A apps.task:celery_app worker --loglevel=info
```

動作確認:

```bash
curl -F "file=@README.md" http://127.0.0.1:8000/invoices
curl http://127.0.0.1:8000/invoices/1
```

## 機能要件
- (api) 請求書アップロード :  invoice moduleでinvoiceレコードを作成し、ocr moduleを呼び出してocrの処理をエンキュー
- (task) OCR: ocrモジュールでocrを実行し、 invoice moduleに結果をdispatchし、invoice moduleで結果をinvoiceレコードに反映

## 非機能要件
- transaction境界は各module単位
- module内から別のmodule呼び出し時にtransactionが壊れないようにmodule単位でコネクション管理
- module間の依存はinvoiceが親でocrが子、invoiceからocrの呼び出しは、ocrのfacade/internal.pyをinfrastructure層から呼ぶ
- ocrからinvoiceへの結果の通知はIFをocr側で定義し、それの受け入れ口をinvoiceのfacadeに置く
- facadeは基本的に実行可能な依存関係の解決をして、appsから呼び出す口を作る役割、facadeのファイル間は依存させない(依存関係を分離してデプロイをapps単位で分けるため)

## 実装メモ

- `invoice.infrastructure.database` と `ocr.infrastructure.database` は同じ MySQL DSN を使う場合でも別 Engine / Session factory を持つ。
- `apps.api` は `invoice.facade.api` だけを呼ぶ。
- `invoice.infrastructure.ocr_client.OcrModuleRequester` が `ocr.facade.internal.enqueue_ocr` を呼ぶため、親から子への依存は invoice infrastructure に閉じている。
- `ocr.core.ports.InvoiceResultDispatcher` が OCR 側の結果通知 IF。実装の `ocr.infrastructure.invoice_dispatcher.InvoiceFacadeResultDispatcher` だけが `invoice.facade.event_receiver` を呼ぶ。
- `AUTO_CREATE_TABLES=true` は boilerplate の簡易起動用。実運用では Alembic などの migration に置き換える。
