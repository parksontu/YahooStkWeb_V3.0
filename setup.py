import json

print("==============================================")
print(" Google API Key 設定程式")
print("==============================================")
print("請從 Google AI Studio 獲取您的 API 金鑰 ويعمل")
print("金鑰看起來會像這樣：AIzaSy... (一長串字元)")

api_key = input("\n請在此貼上您的 GOOGLE_API_KEY，然後按下 Enter：")

if api_key and len(api_key) > 20:
    config = {"api_key": api_key.strip()}
    with open('config.json', 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=4)
    print("\n[成功] API 金鑰已成功儲存到 config.json 檔案中。")
    print("現在您可以執行 python server.py 來啟動主程式了。")
else:
    print("\n[錯誤] 您輸入的 API 金鑰似乎無效，請重新執行 setup.py。")

print("==============================================")

