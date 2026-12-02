# Määritä tarvittavat funktiot
def httpkoodi():
    from paho.mqtt import client

    BROKER = "iot.research.hamk.fi"
    TOPIC = "Laura/Testi"

    def on_connect(client, userdata, flags, reason_code, properties):
        print("Yhdistetty brokeriin")
        client.subscribe(TOPIC)

    def on_message(client, userdata, msg):
        print("Aihe:", msg.topic)
        print("Viesti:", msg.payload.decode())

    client = client.Client(client.CallbackAPIVersion.VERSION2)

    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(BROKER, 1883, 60)

    client.loop_forever()

def liityWifiin():
    import network
    import time

    SSID = "PicoTest"
    PASSWORD = "testi12345"

    wlan = network.WLAN(network.STA_IF)

    wlan.disconnect() # Yhdistyshaasteiden vuoksi poista varmuudeksi yhteys ennen yhdistämistä
    wlan.active(False)

    time.sleep(2)

    wlan.active(True)
    wlan.connect(SSID, PASSWORD)

    #Lisää teksti toiminnan varmistamiseksi
    yrityksia = 100
    while not wlan.isconnected() and yrityksia > 0:
        print("Yhdistetään verkkoon...")
        print("Status:", wlan.status())

        time.sleep(1)
        yrityksia = yrityksia - 1

    ip = wlan.ifconfig()[0]

    print("Wifi yhdistetty. IP-osoite:", ip)

    return ip

def luoServeri():
    import socket

    addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
    server = socket.socket()
    server.bind(addr)
    server.listen(1)

    return server

def lahetaTiedot(conn, ip):
    while True:
        conn, addr = server.accept()
        html = """
        <html>
            <body>
                <h1>Pico W</h1>
                <p>IP address: """ + ip + """</p>
                <p><a href="/led/on"><button>LÄHETÄ TIEDOT</button></a></p>
            </body>
        </html>
        """
        conn.send("HTTP/1.1 200 OK\r\n")
        conn.send("Content-Type: text/html\r\n\r\n")
        conn.send(html)
        conn.close()

def otaVastaanPyyntoja():
    conn, addr = server.accept()
    request = conn.recv(1024).decode()
    print("Yhteys muodostettu osoitteesta: ", addr)

    return conn, request

#def lisaaPainikkeet():
    return """
    <p><a href="/led/on"><button>LED on</button></a></p>
    <p><a href="/led/off"><button>LED off</button></a></p>
    """

def LEDjaMittaa():
    if "GET /led/on" in request:
        led.on()
        anturi.measure()

        # Määrittele tarvittavat muuttujat
        lampotila = anturi.temperature()
        kosteus = anturi.humidity()

    elif "GET /led/off" in request:
        led.off()