import threading
import time

semaphore = threading.Semaphore(1)


def tarea(id, espera=2):
    print(f"Cliente {id} esta intentando retira de su banco")
    with semaphore:
        print(f"Cliente {id} ha retirado su dinero")
        time.sleep(espera)
        print(f"Cliente {id} ha salido del banco")


def simular(clientes=5, espera=2):
    threads = []
    for i in range(clientes):
        thread = threading.Thread(target=tarea, args=(i, espera))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()


if __name__ == "__main__":
    simular()