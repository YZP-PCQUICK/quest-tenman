from django.shortcuts import render
import socket
import re
import paho.mqtt.client as mqtt
import time
from tenmanapp.models import Users

def on_connect(client, userdata, flags, rc):
    print("Connected with result code " + str(rc))
    client.subscribe("tenman_3_mqtt")

def on_message(client, userdata, msg):
    print(msg.topic + " " + str(msg.payload))


client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message
try:
    client.connect("118.178.94.95",1883)#MQTT端口：1883
    client.loop_start()
except Exception as e:
    print(f"MQTT connection failed: {e}")
    

# Create your views here.
def ht_mima(request):
    if request.method == 'POST':
        number = request.POST.get('number', '')
        if number == '1111':
            client.publish("tenman_3_mqtt", "huisho_on")
            return render(request, 'tenmanapp/ht_mima_wancheng.html')
        else:
            return render(request, 'tenmanapp/ht_mima_fanhui.html')
    return render(request, 'tenmanapp/ht_mima.html')

def ht_mima_chenggong(request):
    client.publish("tenman_3_mqtt", "huisho_off")
    return render(request,'tenmanapp/ht_mima_chenggong.html')

def ht_mima_fanhui(request):
    return render(request,'tenmanapp/ht_mima_fanhui.html')

def ht_mima_wancheng(request):
    client.publish("tenman_3_mqtt", "huisho_off")
    return render(request,'tenmanapp/ht_mima_wancheng.html')

def ht_mm(request):
    return render(request,'tenmanapp/ht_mm.html')

def ht_xuanze(request):
    client.publish("tenman_3_mqtt", "all_off")
    return render(request,'tenmanapp/ht_xuanze.html')

def ht_xuanze_ganxie_1(request):
    if request.method == 'POST':
        number = request.POST.get('number', '')
        zh=Users.objects.filter(phone=number).exists()
        if zh:
            ob=Users()
            ob=Users.objects.get(phone=number)
            ob.points+=20
            points=ob.points
            print(points)
            ob.save()
        else:
            return render(request,'tenmanapp/ht_yonghu_wu.html')
        client.publish("tenman_3_mqtt", "all_off")
        return render(request, 'tenmanapp/ht_xuanze_shuju_1.html',{'points':points})
    return render(request,'tenmanapp/ht_xuanze_ganxie_1.html')

def ht_xuanze_ganxie_5(request):
    if request.method == 'POST':
        number = request.POST.get('number', '')
        zh=Users.objects.filter(phone=number).exists()
        if zh:
            ob=Users()
            ob=Users.objects.get(phone=number)
            ob.points+=15
            points=ob.points
            print(points)
            ob.save()
        else:
            return render(request,'tenmanapp/ht_yonghu_wu.html')
        client.publish("tenman_3_mqtt", "all_off")
        return render(request, 'tenmanapp/ht_xuanze_shuju_5.html',{'points':points})
    return render(request,'tenmanapp/ht_xuanze_ganxie_5.html')

def ht_xuanze_ganxie_7(request):
    if request.method == 'POST':
        number = request.POST.get('number', '')
        zh=Users.objects.filter(phone=number).exists()
        if zh:
            ob=Users()
            ob=Users.objects.get(phone=number)
            ob.points+=10
            points=ob.points
            print(points)
            ob.save()
        else:
            return render(request,'tenmanapp/ht_yonghu_wu.html')
        client.publish("tenman_3_mqtt", "all_off")
        return render(request, 'tenmanapp/ht_xuanze_shuju_7.html',{'points':points})
    return render(request,'tenmanapp/ht_xuanze_ganxie_7.html')

def ht_xuanze_ganxie_n(request):
    if request.method == 'POST':
        number = request.POST.get('number', '')
        zh=Users.objects.filter(phone=number).exists()
        if zh:
            ob=Users()
            ob=Users.objects.get(phone=number)
            ob.points+=5
            points=ob.points
            print(points)
            ob.save()
        else:
            return render(request,'tenmanapp/ht_yonghu_wu.html')
        client.publish("tenman_3_mqtt", "all_off")
        return render(request, 'tenmanapp/ht_xuanze_shuju_n.html',{'points':points})
    return render(request,'tenmanapp/ht_xuanze_ganxie_n.html')

def ht_xuanze_wancheng_1(request):
    client.publish("tenman_3_mqtt", "1hao_on")
    return render(request,'tenmanapp/ht_xuanze_wancheng_1.html')

def ht_xuanze_wancheng_5(request):
    client.publish("tenman_3_mqtt", "5hao_on")
    return render(request,'tenmanapp/ht_xuanze_wancheng_5.html')

def ht_xuanze_wancheng_7(request):
    client.publish("tenman_3_mqtt", "7hao_on")
    return render(request,'tenmanapp/ht_xuanze_wancheng_7.html')

def ht_xuanze_wancheng_n(request):
    client.publish("tenman_3_mqtt", "niuko_on")
    return render(request,'tenmanapp/ht_xuanze_wancheng_n.html')

def ht_xuanze_yiman(request):
    return render(request,'tenmanapp/ht_xuanze_yiman.html')

def ht_xuanze_shuju_1(request):
    return render(request,'tenmanapp/ht_xuanze_shuju_1.html')

def ht_xuanze_shuju_5(request):
    return render(request,'tenmanapp/ht_xuanze_shuju_5.html')

def ht_xuanze_shuju_7(request):
    return render(request,'tenmanapp/ht_xuanze_shuju_7.html')

def ht_xuanze_shuju_n(request):
    return render(request,'tenmanapp/ht_xuanze_shuju_n.html')

def ht_yonghu(request):
    if request.method == 'POST':
        number = request.POST.get('number', '')
        ob = Users()
        zh=Users.objects.filter(phone=number).exists()
        if zh:
            ob=Users.objects.get(phone=number)
            points=ob.points
            print(points)
            return render(request, 'tenmanapp/ht_shuju.html',{'points':points})
        else:
            return render(request, 'tenmanapp/ht_yonghu_wu.html')
    return render(request,'tenmanapp/ht_yonghu.html')

def ht_shuju(request):
    return render(request,'tenmanapp/ht_shuju.html')

def ht_zhuce(request):
    if request.method == 'POST':
        number = request.POST.get('number', '')
        ob = Users()
        zh=Users.objects.filter(phone=number).exists()
        if zh:
            return render(request, 'tenmanapp/ht_zhuce_cunzai.html')
        else:
            num=len(str(number))
            if num==11:
                ob.phone=str(number)
                ob.save()
                return render(request, 'tenmanapp/ht_zhuce_chenggong.html')
            else:
                return render(request, 'tenmanapp/ht_zhuce_feifa.html')
    return render(request,'tenmanapp/ht_zhuce.html')

def ht_zhuce_chenggong(request):
    return render(request,'tenmanapp/ht_zhuce_chenggong.html')

def ht_zhuce_cunzai(request):
    return render(request,'tenmanapp/ht_zhuce_cunzai.html')

def ht_yonghu_wu(request):
    return render(request,'tenmanapp/ht_yonghu_wu.html')

def ht_zhuce_feifa(request):
    return render(request,'tenmanapp/ht_zhuce_feifa.html')