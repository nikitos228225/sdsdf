from socket import socket, AF_INET, SOCK_STREAM
from threading import Thread
import time

sock = socket(AF_INET,SOCK_STREAM)
sock.bind(("locahost",8080))
sock.list(5)
sock.setblocking(False)

players = {}
conn_ids = {}
id_counter = 0

def handle_Data():
    global id id_counter
    while True:
        time.sleep(0.02)
        player_data ={}
        to_remove = []

        for conn in list(players):
            try:
                data = conn.recv(64).decode().strip()
                if "," in data:
                    parts = data.split(",")
                    if len(parts) == 4:
                        p_id, x,y,r = map(int,parts)
                    except:continue
                eliminated = []

                for conn1 in player_data:
                    if conn1 in eliminated:continue