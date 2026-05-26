# Pico 與 HC-SR04 接線說明

## 重點

`Raspberry Pi Pico` 有可以提供約 5V 的電源腳位，但它的 `GPIO` 訊號腳位是 3.3V 邏輯。

- `VBUS`：如果 Pico 透過 USB 供電，這裡大約是 5V
- `3V3`：Pico 內建穩壓後的 3.3V
- `GND`：地
- `GP0` 到 `GP28`：GPIO，只能使用 3.3V 邏輯

所以：

- Pico 可以用 `VBUS` 幫 `HC-SR04` 供電
- Pico 的 GPIO 輸出 `HIGH` 時是 3.3V
- Pico 的 GPIO 輸入不能直接承受 5V

## HC-SR04 腳位

| HC-SR04 腳位 | 方向 | 說明 |
| --- | --- | --- |
| `VCC` | 輸入 | 接 5V 電源，例如 Pico 的 `VBUS` |
| `GND` | 地 | 接 Pico 的 `GND` |
| `TRIG` | 輸入 | Pico 用 GPIO 給它觸發訊號 |
| `ECHO` | 輸出 | 會輸出約 5V，不可以直接接 Pico GPIO |

## 只用 HC-SR04 當發聲源

如果只是要讓 `HC-SR04` 發出 40 kHz 超音波 burst，不讀取距離，可以只接三條線：

```text
HC-SR04 VCC  -> Pico VBUS
HC-SR04 GND  -> Pico GND
HC-SR04 TRIG -> Pico GP3
```

這種用法不需要接 `ECHO`。

`TRIG` 是 HC-SR04 的輸入腳，不是固定 3.3V 或 5V。Pico 的 `GP3` 輸出 `HIGH` 時大約是 3.3V，多數 HC-SR04 模組可以把這個訊號判定為 HIGH。

## 如果要讀取距離

如果要使用 `ECHO` 讀距離，不能直接接 Pico，因為 `ECHO` 通常會輸出 5V。需要用分壓電阻或 level shifter 降到約 3.3V。

分壓範例：

```text
HC-SR04 ECHO ---- 1k ohm ----+---- Pico GP2
                             |
                            2k ohm
                             |
                            GND
```

## 限制

不改 HC-SR04 模組的情況下，它不是連續 40 kHz 喇叭。正常觸發一次 `TRIG` 後，模組只會自動發出很短的 40 kHz burst，通常約 8 個週期。

所以這種方法可以做間歇式超音波輸出，但功率和持續性都有限。如果要更強的驅鼠效果，建議另外使用 40 kHz ultrasonic transmitter，並用 transistor、MOSFET 或專用 driver 推動。
