import random
import math
from datetime import datetime

# 停車場基本設定
MAX_CARS = 10
RATE = 30

# 字典：儲存車牌與進場時間
parking = {}
# 串列：儲存歷史停車紀錄
history = []

# 模擬柵門開關
def gate():
    print('柵門開啟，請通行。')
    print('車輛通過，柵門關閉。')

# 車輛進場
def enter(plate):
    plate = plate.strip().upper()
    if not plate:
        print('車牌不可空白！')
        return
    if plate in parking:
        print('此車輛已在停車場內！')
        return
    if len(parking) >= MAX_CARS:
        print('停車場已滿！')
        return
    parking[plate] = datetime.now()
    print('辨識車牌：', plate)
    print('進場時間：', parking[plate].strftime('%Y-%m-%d %H:%M:%S'))
    gate()

# 隨機產生車牌，模擬 Webcam 辨識
def random_enter():
    if len(parking) >= MAX_CARS:
        print('停車場已滿！')
        return
    while True:
        letters = ''.join(random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ') for _ in range(3))
        plate = letters + '-' + str(random.randint(1000, 9999))
        if plate not in parking:
            break
    enter(plate)

# 車輛出場與費用計算
def leave():
    plate = input('請輸入出場車牌：').strip().upper()
    if plate not in parking:
        print('查無此車輛的進場紀錄！')
        return
    start = parking[plate]
    end = datetime.now()
    seconds = max(0, (end - start).total_seconds())
    # 不足一小時以一小時計算，最低收費一小時
    hours = max(1, math.ceil(seconds / 3600))
    fee = hours * RATE
    print('車牌：', plate)
    print('進場時間：', start.strftime('%Y-%m-%d %H:%M:%S'))
    print('出場時間：', end.strftime('%Y-%m-%d %H:%M:%S'))
    print(f'停車時間：{seconds / 60:.2f} 分鐘')
    print(f'應付費用：{fee} 元')
    # 儲存歷史紀錄並釋放車位
    history.append((plate, start, end, seconds, fee))
    del parking[plate]
    gate()

# 顯示停車場狀態
def status():
    print('總車位：', MAX_CARS)
    print('使用中：', len(parking))
    print('剩餘車位：', MAX_CARS - len(parking))

# 查詢場內車輛
def show_cars():
    if not parking:
        print('目前沒有車輛。')
    for plate, start in parking.items():
        print(plate, start.strftime('%Y-%m-%d %H:%M:%S'))

# 查詢歷史紀錄
def show_history():
    if not history:
        print('目前沒有歷史紀錄。')
    for plate, start, end, seconds, fee in history:
        print(f'{plate} | 進場 {start:%Y-%m-%d %H:%M:%S} | 出場 {end:%Y-%m-%d %H:%M:%S} | {seconds / 60:.2f} 分鐘 | {fee} 元')

# 統計本次執行期間的收入
def income():
    print('已離場車輛：', len(history))
    print('累計收入：', sum(record[4] for record in history), '元')

# 主程式：重複顯示選單，直到使用者選擇離開
def main():
    while True:
        print('\n===== 智慧停車場管理系統 =====')
        print('1. 車輛進場\n2. 隨機車輛進場\n3. 車輛出場\n4. 停車場狀態\n5. 場內車輛查詢\n6. 歷史停車紀錄\n7. 營業收入統計\n0. 離開系統')
        choice = input('請選擇功能：').strip()
        if choice == '1':
            enter(input('請輸入進場車牌：'))
        elif choice == '2':
            random_enter()
        elif choice == '3':
            leave()
        elif choice == '4':
            status()
        elif choice == '5':
            show_cars()
        elif choice == '6':
            show_history()
        elif choice == '7':
            income()
        elif choice == '0':
            print('感謝使用智慧停車場管理系統！')
            break
        else:
            print('輸入錯誤，請重新選擇！')

# 執行主程式
if __name__ == '__main__':
    main()
