import gc
import weakref


class Node:
    def __init__(self):
        self.next = None


def main():
    enabled = gc.isenabled()
    gc.disable()

    try:
        a, b = Node(), Node()
        a.next, b.next = b, a

        w = weakref.ref(a)

        del a, b
        print('После del узел жив:', w() is not None)

        gc.collect()
        print('После gc.collect() узел жив:', w() is not None)

    finally:
        if enabled:
            gc.enable()


if __name__ == '__main__':
    main()