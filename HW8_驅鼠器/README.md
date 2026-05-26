# 驅鼠器教學：Pico 2W + HC-SR04

本教學說明如何將 Raspberry Pi Pico 2W 搭配 HC-SR04 超音波感測器組成驅鼠器，並透過 VS Code 的 MicroPico 擴充套件上傳程式。

---

## 材料清單

| 材料 | 數量 |
|---|---|
| Raspberry Pi Pico 2W | 1 |
| HC-SR04 超音波感測器 | 1 |
| 10kΩ 電阻 | 2 |
| 麵包板 | 1 |
| 杜邦線 | 數條 |
| Micro USB 線 | 1 |

---

## 電路原理簡介

- Pico 2W 的 GPIO 腳位只能承受 **3.3V** 訊號
- HC-SR04 的 ECHO 腳位輸出的是 **5V** 訊號
- 因此 ECHO 不能直接接到 GPIO，需要用兩顆 **10kΩ 電阻** 做分壓，將電壓降至 **2.5V** 再接入 Pico

---

## 接線步驟

### Pico 2W 腳位參考圖

```
            USB
        ___________
  GP0  |  1    40 | VBUS  ← HC-SR04 VCC
  GP1  |  2    39 | VSYS
  GND  |  3    38 | GND   ← HC-SR04 GND
  GP2  |  4    37 | 3V3_EN   ↑ ECHO 分壓後接這裡
  GP3  |  5    36 | 3V3      ↑ TRIG 接這裡
       | ...       |
```

### 接線對照表

| HC-SR04 腳位 | 接法 |
|---|---|
| VCC | Pico **VBUS**（Pin 40） |
| GND | Pico **GND**（Pin 38） |
| TRIG | Pico **GP3**（Pin 5） |
| ECHO | 接分壓電路後到 Pico **GP2**（Pin 4） |

### ECHO 分壓電路

ECHO 輸出 5V，需要透過兩顆 10kΩ 電阻分壓才能安全接入 Pico：

```
HC-SR04 ECHO ── 10kΩ ──┬── Pico GP2 (Pin 4)
                        │
                       10kΩ
                        │
                       GND
```

分壓計算：5V × 10k ÷ (10k + 10k) = **2.5V**（在 Pico 安全範圍內，且高於 HIGH 判斷門檻 2.31V）

### 實際接線示意

```
Pico 2W           麵包板            HC-SR04
─────────         ──────────        ────────
VBUS (Pin40) ────────────────────── VCC
GND  (Pin38) ────────────────────── GND
GP3  (Pin5)  ────────────────────── TRIG
GP2  (Pin4)  ── 節點A
                 節點A ── 10kΩ ──── ECHO
                 節點A ── 10kΩ ── GND
```

---

## 程式說明

程式位於 `mouse/main.py`，邏輯如下：

1. 每 20ms 向 HC-SR04 發出一次觸發脈衝（TRIG 拉高 10µs）
2. 感測器自動發出 40kHz 超音波 burst
3. 等待 ECHO 訊號回傳，計算回波時間換算距離
4. 若偵測到 **30cm 以內**有物體，Pico 板載 LED 亮起；否則熄滅

> 可修改 `main.py` 第 8 行的 `CLOSE_CM = 30` 來調整觸發距離（單位：公分）

---

## 安裝開發環境

### 1. 安裝 VS Code

前往 [https://code.visualstudio.com](https://code.visualstudio.com) 下載並安裝。

### 2. 安裝 MicroPico 擴充套件

1. 開啟 VS Code
2. 按 `Ctrl + Shift + X` 開啟擴充套件面板
3. 搜尋 `MicroPico`
4. 點擊 **Install** 安裝

---

## 上傳程式步驟

### 1. 連接 Pico

用 Micro USB 線將 Pico 2W 接到電腦。

### 2. 在 VS Code 中連線 Pico

點擊 VS Code 視窗**左下角**的 `MicroPico` 按鈕，或按 `Ctrl + Shift + P` 輸入：

```
MicroPico: Connect
```

連線成功後，左下角會顯示 `Pico Connected`。

### 3. 開啟專案資料夾

在 VS Code 中開啟本專案資料夾（`File > Open Folder`）。

### 4. 上傳 main.py

在左側檔案總管對 `mouse/main.py` 按右鍵，選擇：

```
Upload file to Pico
```

### 5. 重啟 Pico

按 `Ctrl + Shift + P` 輸入：

```
MicroPico: Reset > Hard
```

Pico 重啟後會自動執行 `main.py`。

---

## 測試方式

| 動作 | 預期結果 |
|---|---|
| 將手放在感測器前 30cm 以內 | 板載 LED **亮起** |
| 將手移開 | 板載 LED **熄滅** |
| 重新接上 USB（不按任何鍵） | 自動執行程式，無需重新上傳 |

---

## 常見問題

**Q：LED 一直亮，沒有放手也亮**
確認 `main.py` 的 `CLOSE_CM` 數值，若設太大（如 400），室內牆壁也會觸發。建議設為 30。

**Q：LED 完全不亮**
- 確認 USB 有接好，左下角顯示 `Pico Connected`
- 確認 ECHO 分壓電路有正確接兩顆 10kΩ 電阻
- 確認 TRIG 接在 GP3（Pin 5），ECHO 分壓後接在 GP2（Pin 4）

**Q：上傳後沒有反應**
重新執行 `MicroPico: Reset > Hard`，確保程式有重新啟動。
