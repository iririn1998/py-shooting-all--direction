# py-shooting-all-ßdirection

Pythonで簡単な全方位シューティングゲーム

ver. 1.0.0

## 概要

このプロジェクトはPygameを使用した2Dの全方位シューティングゲームです。プレイヤーはマウスカーソルに向かって敵に射撃し、敵の衝突を回避する必要があります。

<img width="788" height="593" alt="スクリーンショット 2025-10-18 9 13 50" src="https://github.com/user-attachments/assets/8e6ae36d-6444-499e-a2f6-61ac3c6cbd16" />

## ゲーム操作

- **移動**: 矢印キー（上下左右）
- **射撃**: マウスクリック（カーソルの方向）

## プロジェクト構成

```
py-shooting-all-direction/
├── src/
│   ├── main.py                 # メイン処理
│   ├── actors.py               # ゲームオブジェクト（プレイヤー、敵、弾）
│   ├── field.py                # ゲーム環境（背景、スコア）
│   ├── utils.py                # ユーティリティ（画像、フォント管理）
│   ├── images/                 # ゲーム画像資源
│   │   ├── Background.png
│   │   ├── Player.png
│   │   ├── Enemy1.png - Enemy4.png
│   │   ├── Bullet.png
│   │   ├── Target.png
│   │   └── HPbar.png / HPbar-fill.png
│   └── fonts/                  # フォント
│       └── HeadlinerNo.45 DEMO.ttf
├── run_game.py                 # ゲーム起動スクリプト
├── pyproject.toml              # プロジェクト設定
├── .python-version             # Python バージョン管理
├── uv.lock                      # 依存パッケージロックファイル
└── README.md                    # このファイル
```

## セットアップと実行

### 前提条件

- Python 3.13 以上
- [uv](https://github.com/astral-sh/uv) - Pythonパッケージマネージャー
- macOS の場合: Homebrew でインストールされた以下のライブラリ
  - SDL2
  - pkg-config
  - freetype

### インストール（macOS）

#### 1. Homebrew で必要なライブラリをインストール

```bash
brew install sdl2 pkg-config freetype
```

#### 2. Python 依存ライブラリをインストール

```bash
uv sync
```

### 実行

ゲームを起動するには、プロジェクトルートから以下のコマンドを実行します：

```bash
uv run python run_game.py
```

ゲーム画面が起動し、プレイできます。

## ゲーム詳細

- **ウィンドウサイズ**: 800x600
- **フレームレート**: 30 FPS
- **敵の最大数**: 100 体
- **クリア条件**: スコア 10000 点到達
- **ゲームオーバー条件**: プレイヤーの HP が 0 になる
