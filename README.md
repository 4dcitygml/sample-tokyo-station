# 東京駅 建物データ（練習リポジトリ）

<!-- practice-repo-template: 4dcitygml デモリポ sample-tokyo-station の README。
東京駅を含む千代田区メッシュの CityGML を、必要時に手動リセットする練習環境として公開。
自治体の本運用ではなく、ツール・提案の流れ・協働管理の学習用。 -->

東京駅を含む千代田区データセットの建物データ（CityGML）を協働管理しています。誰でも
編集ツールで変更を提案でき、都市の人がひとつずつ確認してからデータに取り込みます。
**このリポジトリは必要時に初期状態へ戻す練習用サンドボックスです** —
本番の都市データに参加する前に、編集ツールと提案の流れを安心して学べます。

- **はじめかた（練習）**: ターミナルを開いて（開き方は
  [はじめかた 1 節](docs/ja/getting-started.md#1-クイックスタート-ワンコマンド)）1 行貼り付けるだけです。
  macOS（ターミナル）:
  ```
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/4dcitygml/tools/install-v1/install/citygml.sh)" -- 4dcitygml/sample-tokyo-station
  ```
  Windows（PowerShell）:
  ```
  & ([scriptblock]::Create((irm https://raw.githubusercontent.com/4dcitygml/tools/install-v1/install/citygml.ps1))) 4dcitygml/sample-tokyo-station
  ```
  共有編集ツールが `4dcitygml/tools` からダウンロード・検証され、この都市に接続します。
  データの取得も、提案を都市に送るのもツールが行います。2 回目の開き方
  （デスクトップ用アイコンがあってもなくても）は
  [はじめかた 7 節](docs/ja/getting-started.md#7-2-回目以降) を参照してください。この 1 行はインストールにも起動にも使え、もう一度
  実行しても安全です。新しい版はツールの画面の中で案内されます。2026 年 9 月より前に
  スターターキットで入れた方は、一度だけこの 1 行を実行し直してください（以前のものは
  そのまま残り、消しても構いません）。
  詳しい手順と、Git を直接使う方法は [はじめかた](docs/ja/getting-started.md) を参照してください。
- **練習用写真**: `docs/practice-photos/` に、この地区の建物の外観写真 4 枚（CC0／パブリック
  ドメイン）があります。テクスチャエディタの練習に使えます。出所は
  [CREDITS.md](docs/practice-photos/CREDITS.md) を参照してください。
- **データ出典・ライセンス**: `4dcitygml.json` の `attribution` / `license` を参照
  （3D都市モデル Project PLATEAU 千代田区（2023年度）／国土交通省 — CC BY 4.0）。

## データをビューアでそのまま見る

編集に参加せず CityGML を眺めるだけなら、KIT（カールスルーエ工科大学）の
無償 Windows ビューア **[KITModelViewer](https://www.iai.kit.edu/english/4561.php)**
（旧 FZKViewer の後継）で、このリポジトリの GML をそのまま開けます。
CityGML 2.0 世代の旧 [FZKViewer](https://www.iai.kit.edu/english/1648.php)
（6.3 で開発終了）でも表示できます。

- テクスチャ付きで見るには、GML 単体ではなく**リポジトリ一式**
  （Code → Download ZIP、またはクローン）を取得し、フォルダ構成を保ったまま
  `13101_chiyoda-ku_pref_2023_citygml_1_op/udx/bldg/` の GML を開いてください
  （テクスチャは隣の `53394611_bldg_6697_appearance/` から相対参照されます）。
- 属性の編集・提案まで行う場合は、上記「はじめかた（練習）」の共有編集ツールを
  使ってください。

## 練習環境について

本番データに影響を与えずに、ツールと提案の流れを練習するためのサンドボックスです。

- **すべての提案を確認**: どの提案にも自動チェックがかかり、都市の人が確認してから
  データに取り込まれます。
- **手動リセット**: 必要なときに、管理者がデータを最初の状態（`baseline`）へ戻します
  （履歴は残ります）。取り込まれた提案も、リセットで元に戻ります。

## 記録についてのお知らせ

練習の提案（GitHub の Issue）、プルリクエスト、自動チェックのコメントは公開リポジトリ上の通常の GitHub 履歴として残ります。
現在、これらを別の練習ログ用リポジトリへ収集・保存する処理は有効化していません。
公開してよい情報だけを提案、プルリクエスト、コメントへ記載してください。

---

CityGML は Open Geospatial Consortium（OGC）の標準規格です。本プロジェクトは
OGC の関連団体・公認プロジェクトではありません。
