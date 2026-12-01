# Määritä tarvittavat funktiot
def liityWifiin():
    import network
    import time

    SSID = "LHS!25"
    PASSWORD = "14021494"

    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(SSID, PASSWORD)

    #Lisää teksti toiminnan varmistamiseksi
    print("Yhdistetään verkkoon...")
    while not wlan.isconnected():
        time.sleep(1)

    ip = wlan.ifconfig()[0]
    print("IP-osoite:", ip)

def luoServeri():
    import socket

    addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
    server = socket.socket()
    server.bind(addr)
    server.listen(1)

def luoHTML():
    while True:
        conn, addr = server.accept()
        html = """
        <html>
        <body>
        <h1>Pico W</h1>
        <p>IP address: """ + ip + """</p>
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

def lisaaPainikkeet():
    <p><a href="/led/on"><button>LED on</button></a></p>
    <p><a href="/led/off"><button>LED off</button></a></p>

def vilkutaLED():
    if "GET /led/on" in request:
        led.on()
    elif "GET /led/off" in request:
        led.off()