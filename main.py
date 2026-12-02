# Lisää tarvittavat kirjastot ja hae tiedostot
import network
import time
import dht
import machine

from machine import Pin
from dht import DHT22
from umqtt.simple import MQTTClient
from funktiot import httpkoodi, liityWifiin, luoServeri, lahetaTiedot, otaVastaanPyyntoja, LEDjaMittaa

# Ledin määritys
led = Pin("LED", Pin.OUT)

# Anturin määritys
anturi = dht.DHT22(Pin(21))
# Alkuarvojen määritys    
vanha_lampo = None
vanha_kosteus = None

# Liity Wifiin ja ilmoita yhteyden olevan ok

liityWifiin()
print("Wifi yhdistyi.")

# Yhdistä MQTT brokeriin
BROKER = "iot.research.hamk.fi"

client = MQTTClient(
    b"picow",
    BROKER,
    keepalive=60
)

client.connect()
print("Yhdistetty MQTT brokeriin")

# Luo serveri sekä HTML-sivu
luoServeri()
print("Serveri luotu.")

# Luo silmukka, joka lähettää tiedot MQTT:lle lämpötilan ja kosteuden muutosten tarkistamiseksi
while True:
    otaVastaanPyyntoja()

    # Mittaa lämpö ja kosteus, pidä LED päällä
    LEDjaMittaa()
    # Tulosta lämpötila, kosteus ja tieto tulostuksesta
    print("Lampotila: ", lampotila, "°C")
    print("Kosteus: ", kosteus, "%")

    # Luo muuttuja viestin lähetykselle
    lahetysOk = False

    # Mittaa ja lähetä lämpötila, jos muutos
    if lampotila != vanha_lampo:
        client.publish(
                b"HAMK/Fo/DHT22/amk1021056/lampotila",
                ("Lämpötila: " + str(lampotila)).encode()
        )

        vanha_lampo = lampotila
        lahetysOk = True

    # Mittaa ja lähetä kosteus, jos muutos
    if kosteus != vanha_kosteus:
        client.publish(
                b"HAMK/Fo/DHT22/amk1021056/kosteus",
                ("Kosteus: " + str(kosteus)).encode()       
        )

        vanha_kosteus = kosteus
        lahetysOk = True

    time.sleep(1)
    led.off()

    
    # Tulosta lämpötila, kosteus ja tieto tulostuksesta
    print("Lampotila: ", lampotila)
    print("Kosteus: ", kosteus)
    if lahetysOk:
        print("MQTT viesti lähetetty: Kyllä.")
    else:
        print("MQTT viesti lahetetty: Ei.")
    print("")


    # Mittaa 10s välein
    time.sleep(10)
    continue

# Lähetä tiedot
lahetaTiedot()

# Katkaise yhteys
client.disconnect()
