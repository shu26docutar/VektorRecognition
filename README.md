# ベクトル認識ツール（outputDifferenceSpot.py）

自作ゲーム作成時に間違い探しのデータ(座標)を作成するために作成したツールです。

本pythonは二つの画像をベクトルで認識を行い、差分が出た箇所ををjsonファイルにデータ化します。

こちらの画像は正しい画像(ベースになる画像)になります。
※学習のためWEBから拾ってきた画像になります。ご了承ください。
![alt text](correct_image.png)

こちらは誤っている画像(ベースの画像に手が加えられた画像)になります。正しい画像と比較し、ない部分やずれている部分を本ツールで検知します。
![alt text](wrong_image.png)


実行した結果、diff_result.pngファイルとout.jsonファイルが作成されます。

作成されたデータは以下の画像のように作成したjsonファイルを元に、どの部分が差分として検知されたのかを赤枠で囲み表します。
本ツールは多少のずれが発生してしまうため、手修正が必要になります。
![alt text](diff_result.png)


# ベクトル認識修正確認ツール（checkFixSpotData.py）

本ツールはベクトル認識で出力したデータを補正して、正しく修正ができたか、赤く囲まれている線はどのIDと紐づいているか確認する際に使用するツールです。

スクリプトを実行するとout_checked.pngファイルのみ作成されます。

垢枠内に示されている数値がjsonデータのidになります。
手修正が必要なケースもあるためそれぞれ画像にy軸x軸の座標の目盛を用意しました。

![alt text](out_checked.png)

このツールでは**jsonデータの整合制を可視化**できるようにするためのツールなため、out_checked.pngの画像だけ生成され、jsonファイルの生成は行われません。

# CSV→JSON変換ツール(changeJson.py)

自作ゲーム作成時にCSVで作成したストーリの台本を、システムで使用できるようにするためJSON形式に変換しました。

その際に本pythonを使用して、csvに記載されている情報をファイルに変換するツールです。

CSVはUTF-8,UTF-8(BOM)どちらでも使用可能になっており、JSONファイルの形式はUTF-8として出力されます。

```csv:csv.csv
phase,speaker,word,parson1,parson2,background
phase1,UserA,Hello,UserA,,Sunny
```

上記はpythonに取り込むCSVのサンプルです。
CSVをフォルダに配置し、pythonを実行ことでJSONに変換することができます。
出力されるデータはObjectと配列が組み合わさったデータが出力されます。

まず、phase1 はオブジェクト配列です。phaseをキーにしたオブジェクトで、各phaseの値はオブジェクト配列です。オブジェクトの中にオブジェクト配列がネストされてます。

CSVの項目を変更した際は、python内のマッピング情報を変更することでJSONの構成を変更することができます。

```python:changeJson.py
hase = row['phase']

item = {
    "speaker": row["speaker"],
    "word": row["word"],
    "parson1": row["parson1"],
    "parson2": row["parson2"],
    "background": row["background"]
}
```

上記のマッピングの状態で実行すると出来上がるJSONの構成は以下のようになります。

```json:output.JSON
{
    "phase1": [
        {
            "speaker": "UserA",
            "word": "Hello",
            "parson1": "UserA",
            "parson2": "",
            "background": "Sunny"
        },
    ]
}
```