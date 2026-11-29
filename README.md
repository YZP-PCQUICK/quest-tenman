# QuestTenman

> 基于物联网的卡车安全辅助驾驶系统。车载端用 ESP32 采集环境数据，
> 云端用 Django 汇总展示，网页端可实时查看车辆状态与告警记录。
>
> An IoT-based driving assistance system for trucks. The onboard ESP32
> collects environmental data, a Django backend aggregates it, and the web
> dashboard shows live vehicle status and alarm history.

官方网站 / Official website: [www.pcquick.cn](https://www.pcquick.cn)

---

## 目录 / Table of Contents

- [项目简介 / Introduction](#项目简介--introduction)
- [系统组成 / System Overview](#系统组成--system-overview)
- [功能特性 / Features](#功能特性--features)
- [项目结构 / Project Structure](#项目结构--project-structure)
- [硬件清单 / Hardware](#硬件清单--hardware)
- [安装部署 / Installation](#安装部署--installation)
- [配置说明 / Configuration](#配置说明--configuration)
- [固件烧录 / Firmware](#固件烧录--firmware)
- [许可证 / License](#许可证--license)

---

## 项目简介 / Introduction

**中文**

卡车在长途运输中容易因视线盲区、疲劳驾驶引发事故。QuestTenman 用低成本的
ESP32 和传感器做了一套路端辅助系统：

- 车身周边用超声波/摄像头感知障碍物
- 车内屏幕实时显示距离与告警
- 数据通过 WiFi 上传，云端留存行车记录
- 网页端供车队管理员查看多台车辆状态

**English**

Long-haul trucks are prone to accidents from blind spots and driver fatigue.
QuestTenman builds a low-cost assistance system on ESP32:

- Ultrasonic and camera sensors watch the area around the vehicle
- An in-cab screen shows distances and warnings in real time
- Data is uploaded over WiFi and archived in the cloud
- A web dashboard lets fleet managers monitor multiple vehicles

---

## 系统组成 / System Overview

```
   ┌──────────────┐
   │  ESP32 车载端 │  超声波 / 摄像头 / 蜂鸣器 / 屏幕
   └──────┬───────┘
          │ WiFi (HTTP)
          ▼
   ┌──────────────┐
   │ Django 服务端 │  数据存储 / 告警判定 / 接口
   └──────┬───────┘
          │
          ▼
   ┌──────────────┐
   │   网页控制台   │  实时状态 / 历史记录
   └──────────────┘
```

---

## 功能特性 / Features

| 功能 | 说明 |
|---|---|
| **障碍物测距** | 超声波实时测距，超过阈值触发蜂鸣告警 |
| **车内显示** | ST7789 屏幕显示距离数值和状态 |
| **数据上传** | WiFi 定时上报，断网时本地缓存 |
| **网页控制台** | 查看车辆列表、实时数据、历史告警 |
| **用户管理** | 车队账号、权限分级 |
| **PCB 设计** | 附完整嘉立创工程，可直接打板 |

| Feature | Description |
|---|---|
| **Distance sensing** | Real-time ultrasonic ranging with buzzer alarm on threshold |
| **In-cab display** | ST7789 screen showing distance and status |
| **Data upload** | Periodic WiFi reporting with local buffering offline |
| **Web dashboard** | Vehicle list, live data, alarm history |
| **User management** | Fleet accounts with role-based access |
| **PCB design** | Complete JLC EDA project included, ready to fabricate |

---

## 项目结构 / Project Structure

```
QuestTenman/
├── esp32/                ESP32 固件
│   ├── boot.py           启动脚本
│   ├── main.py           主逻辑：测距、显示、上报
│   ├── st7789.py         屏幕驱动
│   └── umail.py          WiFi 上报
├── Firmware/             MicroPython 固件
│   └── esp32-20220618-v1.19.1.bin
├── PCB/                  嘉立创 EDA 工程
│   ├── tenman_4.eprj     原理图
│   └── tenman_4_CAM.eprj 制造文件
├── tenmanweb/            Django 后端
│   ├── settings.py       配置
│   ├── urls.py           路由
│   └── tenmanapp/        主应用（用户、数据、告警）
├── templates/            页面模板
├── static/               静态资源
├── manage.py
└── requirements.txt
```

---

## 硬件清单 / Hardware

| 器件 | 型号 | 数量 |
|---|---|---|
| 主控 | ESP32-WROOM-32 | 1 |
| 超声波模块 | HC-SR04 | 2–4 |
| 显示屏 | ST7789 SPI 1.8" | 1 |
| 蜂鸣器 | 有源 5V | 1 |
| 电源 | 12V→5V 降压模块 | 1 |
| PCB | 见 `PCB/tenman_4.eprj` | 1 |

| Part | Model | Qty |
|---|---|---|
| MCU | ESP32-WROOM-32 | 1 |
| Ultrasonic | HC-SR04 | 2–4 |
| Display | ST7789 SPI 1.8" | 1 |
| Buzzer | Active 5V | 1 |
| Power | 12V→5V buck | 1 |
| PCB | See `PCB/tenman_4.eprj` | 1 |

PCB 打板：把 `PCB/tenman_4_CAM.eprj` 上传到 [嘉立创](https://www.jlc.com/) 即可下单。

To fabricate: upload `PCB/tenman_4_CAM.eprj` to [JLCPCB](https://www.jlc.com/).

---

## 安装部署 / Installation

### 1. 获取代码 / Clone

```bash
git clone https://github.com/YZP-PCQUICK/quest-tenman.git
cd quest-tenman
```

### 2. 创建环境 / Create environment

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS / Linux
```

### 3. 安装依赖 / Install dependencies

```bash
pip install -r requirements.txt
```

### 4. 配置 / Configure

```bash
copy config.example.json config.local.json     # Windows
cp config.example.json config.local.json       # macOS / Linux
```

填入数据库密码和 SECRET_KEY。
Fill in your database password and SECRET_KEY.

### 5. 初始化数据库 / Initialize database

```bash
python manage.py migrate
python manage.py createsuperuser
```

> 生产环境默认用 MySQL。如果你还没有 MySQL，把 `settings.py` 里的
> `ENGINE` 改成 `django.db.backends.sqlite3` 可以先跑起来。
>
> Production defaults to MySQL. Without one, switch `ENGINE` in `settings.py`
> to `django.db.backends.sqlite3` to get started.

### 6. 启动 / Start

```bash
python manage.py runserver 0.0.0.0:8000
```

访问 / Open: `http://localhost:8000`

---

## 配置说明 / Configuration

隐私配置放 `config.local.json`（已在 `.gitignore` 中）：

| 键 / Key | 说明 / Description |
|---|---|
| `secret_key` | Django SECRET_KEY |
| `db_name` / `db_user` / `db_password` / `db_host` / `db_port` | 数据库连接 |

环境变量优先 / Environment variables take precedence:

```bash
set TENMAN_DB_PASSWORD=your-password
set TENMAN_SECRET_KEY=your-secret
```

---

## 固件烧录 / Firmware

1. 用数据线连接 ESP32
2. 用 **Thonny** 或 **esptool** 烧录 `Firmware/esp32-20220618-v1.19.1.bin`
3. 把 `esp32/` 下的 `.py` 文件全部上传到开发板
4. 修改 `esp32/umail.py` 里的 WiFi 名称、密码和服务器地址
5. 重启开发板

1. Connect the ESP32 over USB
2. Flash `Firmware/esp32-20220618-v1.19.1.bin` with **Thonny** or **esptool**
3. Upload every `.py` file under `esp32/` to the board
4. Edit the WiFi SSID, password and server URL in `esp32/umail.py`
5. Reboot the board

> 注意：波特率 115200，烧录前确认串口未被占用。
> Note: baud rate 115200; make sure the serial port is free before flashing.

---

## 许可证 / License

本项目采用 [MIT License](LICENSE)。

Licensed under the [MIT License](LICENSE).

---

<p align="center">
  <sub>为长途司机多一双眼睛 · An extra pair of eyes for long-haul drivers</sub>
</p>
