import logging
import socket

module_logger = logging.getLogger("dz.new")
# def main():

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind(('', 55000))
sock.listen(10)
print('Server is running, please, press ctrl+c to stop')
while True:
    conn, addr = sock.accept()
    print('connected:', addr)
    data = conn.recv(1024)
    logger = logging.getLogger("newApp.dz.add")
    logger.info(f"Send massage")
    print(str(data))
    conn.send(data.upper())
    logger.info(f"Close connection")
    conn.close()

# if __name__ == "__main__":
#     main()