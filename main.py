import hid
import time

VID = 0x5131
PID = 0x2007
POS_MAIN = 3
POS_GPU = 13
POS_BETWEEN_FAN = 21
POS_END_FAN = 22

def send_packet(dev, data):
    packet = [0x00] + data
    dev.write(packet)

def main():
    dev = hid.device()
    dev.open(VID, PID)

    base = [i for i in range(64)]
    base[POS_MAIN] = 11   # dejamos visible el número principal
    base[POS_GPU] = 24    # dejamos visible el número de GPU
    base[POS_BETWEEN_FAN] = 77    # dejamos visible el número de FAN
    base[POS_END_FAN] = 100   # dejamos visible el número de FAN
    try:
        print(f"Enviando paquete base: {base}")
        send_packet(dev, base)
        time.sleep(2)

        for pos in range(12, 24):
            if pos == POS_MAIN:
                continue
            if pos == POS_BETWEEN_FAN:
                print("BETWEEN_FAN pos, skipping")
                continue
            if pos == POS_END_FAN:
                print("END_FAN pos, skipping")
                continue

            for value in range(35, 128):
                test = base.copy()
                test[POS_GPU] = value
                print(f"pos {POS_GPU} -> {value }")
                send_packet(dev, test)
                time.sleep(0.2)

            send_packet(dev, base)
            time.sleep(0.2)

    finally:
        dev.close()

if __name__ == "__main__":
    main()