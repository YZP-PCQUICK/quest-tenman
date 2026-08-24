import time
from machine import Pin, SPI,PWM
import network
from umqttsimple import MQTTClient
from uQR import QRCode
import st7789
import socket
import machine
import re

tft = st7789.ST7889_Image(SPI(2, 60000000), dc=Pin(2), cs=Pin(5), rst=Pin(15))
tft.fill(st7789.color565(255, 255, 255))

p22 = PWM(Pin(22))
p22.freq(50)
p22.duty_u16(1638)
p21 = PWM(Pin(21))
p21.freq(50)
p21.duty_u16(1638)
p17 = PWM(Pin(17))
p17.freq(50)
p17.duty_u16(1638)
p16 = PWM(Pin(16))
p16.freq(50)
p16.duty_u16(1638)
p0 = PWM(Pin(0))
p0.freq(50)
p0.duty_u16(1638)

wifi_id = 'PCQUICK'
wifi_password = '88888888'
wifi_time = 1
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
if not wlan.isconnected():
    wlan.connect(wifi_id, wifi_password)
    while not wlan.isconnected():
        print("正在wifi..." + str(wifi_time))
        wifi_time += 1
        time.sleep(1)
print('wifi连接成功:', wlan.ifconfig()[0])
wifi_ip = wlan.ifconfig()[0]

server_ip = '112.124.47.65:8081'
qr = QRCode(border=2)
qr.add_data('http://'+str(server_ip))
matrix = qr.get_matrix()
row_len = len(matrix)
col_len = len(matrix[0])
scale_rate = 7
buffer_black = bytearray(scale_rate * scale_rate * 2)  
buffer_white = bytearray(scale_rate * scale_rate * 2)  
color_black = st7789.color565(0, 0, 0)
color_black_byte1 = color_black & 0xff00 >> 8
color_black_byte2 = color_black & 0xff
color_white = st7789.color565(255, 255, 255)
color_white_byte1 = color_white & 0xff00 >> 8
color_white_byte2 = color_white & 0xff
for i in range(0, scale_rate * scale_rate * 2, 2):
    buffer_black[i] = color_black_byte1
    buffer_black[i + 1] = color_black_byte2
    buffer_white[i] = color_white_byte1
    buffer_white[i + 1] = color_white_byte2
for row in range(row_len):
    for col in range(col_len):
        if matrix[row][col]:
            tft.show_img(row * scale_rate, col * scale_rate, row * scale_rate + scale_rate - 1, col * scale_rate + scale_rate - 1, buffer_black)
        else:
            tft.show_img(row * scale_rate, col * scale_rate, row * scale_rate + scale_rate - 1, col * scale_rate + scale_rate - 1, buffer_white)
        col += 1
    row += 1
print('显示二维码成功')

def sub_cb(topic, msg):
    print(topic, msg)
    if topic.decode("utf-8") == "mqtt_esp32" and msg.decode("utf-8") == "all_off":
        p22.duty_u16(1638)
        p21.duty_u16(1638)
        p16.duty_u16(1638)
        p17.duty_u16(1638)
        p0.duty_u16(1638)
    elif topic.decode("utf-8") == "mqtt_esp32" and msg.decode("utf-8") == "5hao_on":
        p22.duty_u16(4915)
    elif topic.decode("utf-8") == "mqtt_esp32" and msg.decode("utf-8") == "7hao_on":
        p21.duty_u16(4915)
    elif topic.decode("utf-8") == "mqtt_esp32" and msg.decode("utf-8") == "1hao_on":
        p17.duty_u16(4915)
    elif topic.decode("utf-8") == "mqtt_esp32" and msg.decode("utf-8") == "niuko_on":
        p16.duty_u16(4915)
    elif topic.decode("utf-8") == "mqtt_esp32" and msg.decode("utf-8") == "huisho_off":
        p0.duty_u16(1638)
    elif topic.decode("utf-8") == "mqtt_esp32" and msg.decode("utf-8") == "huisho_on":
        p0.duty_u16(4915)

c = MQTTClient("umqtt_client", "112.124.47.65")
c.set_callback(sub_cb)
c.connect() 
c.subscribe(b"mqtt_esp32")

while True:
    c.check_msg()
    time.sleep(1)



