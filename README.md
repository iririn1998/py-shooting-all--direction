# py-shooting-all-ßdirection

Pythonで簡単な全方位シューティングゲーム

ver. 1.0.0

## 概要

このプロジェクトはPygameを使用した2Dの全方位シューティングゲームです。プレイヤーはマウスカーソルに向かって敵に射撃し、敵の衝突を回避する必要があります。

## ゲーム操作

- **移動**: 矢印キー（上下左右）
- **射撃**: マウスクリック（カーソルの方向）

## プロジェクト構成

```
py-shooting-all-direction/
├── src/
│   └── all-direction-shooting/     # ゲーム本体
│       ├── main.py                 # メイン処理
│       ├── actors.py               # ゲームオブジェクト（プレイヤー、敵、弾）
│       ├── field.py                # ゲーム環境（背景、スコア）
│       ├── utils.py                # ユーティリティ（画像、フォント管理）
│       ├── images/                 # ゲーム画像資源
│       └── fonts/                  # フォント
├── requirements.txt                # Python依存ライブラリ
└── README.md                        # このファイル
```

## セットアップと実行

### 前提条件

- Python 3.11 以上
- pip（Python パッケージマネージャー）

### インストール

1. 依存ライブラリをインストール

```bash
pip install -r requirements.txt
```

### 実行

ゲームを起動します

```bash
cd src/all-direction-shooting
python3 main.py
```

ゲーム画面が起動し、プレイできます。

## ゲーム詳細

- **ウィンドウサイズ**: 800x600
- **フレームレート**: 30 FPS
- **敵の最大数**: 100 体
- **クリア条件**: スコア 10000 点到達
- **ゲームオーバー条件**: プレイヤーの HP が 0 になる

## ライセンス

-
