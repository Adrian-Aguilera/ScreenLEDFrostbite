import hid
import time

VID = 0x5131
PID = 0x2007
POS_MAIN = 3
POS_GPU = 13
POS_FAN = 22

def send_packet(dev, data):
    packet = [0x00] + data
    dev.write(packet)

def main():
    dev = hid.device()
    dev.open(VID, PID)

    base = [i for i in range(64)]
    base[POS_MAIN] = 11   # dejamos visible el número principal
    base[POS_GPU] = 24    # dejamos visible el número de GPU
    base[POS_FAN] = 77    # dejamos visible el número de FAN

    try:
        send_packet(dev, base)
        time.sleep(2)

        for pos in range(22, 64):
            if pos == POS_MAIN:
                continue
            if pos == POS_GPU:
                print("GPU pos, skipping")
                continue
            if pos == POS_FAN:
                print("FAN pos, skipping")
                continue

            for value in [0, 1, 10, 22, 44, 77, 99]:
                test = base.copy()
                test[pos] = value
                print(f"pos {pos} -> {value}")
                send_packet(dev, test)
                time.sleep(0.2)

            send_packet(dev, base)
            time.sleep(0.2)

    finally:
        dev.close()

if __name__ == "__main__":
    main()