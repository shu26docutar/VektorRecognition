import csv
import json

csv_file = ''  # 入力CSVファイル名
json_file = ''  # 出力JSONファイル名

result = {}

with open(csv_file, encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    for row in reader:
        phase = row['phase']
        # "フェーズ"以外のデータだけ抽出
        item = {
            "speaker": row["speaker"],
            "word": row["word"],
            "parson1": row["parson1"],
            "parson2": row["parson2"],
            "background": row["background"]
        }
        # グループ化
        if phase not in result:
            result[phase] = []
        result[phase].append(item)

with open(json_file, 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=4)

print("変換完了！")