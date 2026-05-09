# CurrencyLens（日本語）

## 概要

CurrencyLens は Streamlit を利用した為替分析用の Web ダッシュボードです。
Yahoo Finance からデータを取得し、以下の分析機能を提供します。

- ローソク足チャート
- 日次リターン分析
- ローリング統計
- ボリンジャーバンド
- 線形回帰による価格予測
- モンテカルロシミュレーション
- Prophet 予測
- ADF 定常性検定
- 相関行列

## インストール

1. 仮想環境を作成
2. 仮想環境を有効化
3. 実行依存をインストール

Windows PowerShell:
- python -m venv .venv
- .\.venv\Scripts\Activate.ps1
- pip install -r requirements.txt

Linux/macOS:
- python3 -m venv .venv
- source .venv/bin/activate
- pip install -r requirements.txt

## Web アプリ起動

- streamlit run app/web_app.py

既定の URL は http://localhost:8501 です。

## 任意: 実行ファイル化

実行ファイル化は任意で、主にデプロイの利便性のためです。

1. ビルド依存をインストール:
- pip install -r requirements-build.txt

2. ビルド実行:
- pyinstaller FX_Forecast.spec --clean

## Linux サーバーへのデプロイ

推奨は Web サービスとしての運用です。

- Python と実行依存をインストール
- systemd で Streamlit プロセスを管理
- 必要に応じて Nginx をリバースプロキシとして利用

## セキュリティと OSS 公開

- ローカル仮想環境はコミットしない
- ビルド成果物はコミットしない
- 端末固有の絶対パスはコミットしない
- 秘密情報は環境変数またはローカル設定に保存
