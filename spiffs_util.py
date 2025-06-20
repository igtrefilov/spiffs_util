#!/usr/bin/env python3
import argparse
import os
import socket
import sys

CHUNK_SZ = 1024


def print_progress(sent, total, width=40):
    filled = int(width * sent // total)
    bar = '█' * filled + '-' * (width - filled)
    pct = sent * 100 // total
    sys.stdout.write(f'\r|{bar}| {pct:3d}% ({sent}/{total} B)')
    sys.stdout.flush()


def tcp_send_recv(ip, port, msg, recv_all=False):
    with socket.socket() as s:
        s.connect((ip, port))
        s.sendall(msg)
        data = []
        while True:
            chunk = s.recv(4096)
            if not chunk:
                break
            text = chunk.decode('utf-8', 'ignore')
            data.append(text)
            if not recv_all or 'END\n' in text:
                break
        return ''.join(data)


def cmd_tree(args):
    req = f"TREE {args.remote_dir}\r\n".encode()
    print(tcp_send_recv(args.ip, args.port, req, recv_all=True).strip())


def cmd_listen(args):
    req = f"LIST {args.remote_dir}\r\n".encode()
    print(tcp_send_recv(args.ip, args.port, req, recv_all=True).strip())


def cmd_mkdir(args):
    req = f"MKDIR {args.target}\r\n".encode()
    print(tcp_send_recv(args.ip, args.port, req).strip())


def cmd_del(args):
    req = f"DEL {args.target}\r\n".encode()
    print(tcp_send_recv(args.ip, args.port, req).strip())


def cmd_copy(args):
    local = args.local_file
    remote_dir = args.remote_dir.rstrip('/')
    fname = os.path.basename(local)
    size = os.path.getsize(local)

    header = f"STORE {remote_dir}/{fname} {size}\r\n".encode()
    s = socket.socket(); s.connect((args.ip, args.port)); s.sendall(header)
    ok = s.recv(16)
    if not ok.startswith(b'OK'):
        print("ESP32 error:", ok.decode().strip()); s.close(); return

    sent = 0
    with open(local, 'rb') as f:
        while True:
            chunk = f.read(CHUNK_SZ)
            if not chunk: break
            s.sendall(chunk)
            sent += len(chunk)
            print_progress(sent, size)
    sys.stdout.write('\n')

    done = s.recv(16)
    print(done.decode().strip())
    s.close()


def cmd_get(args):
    remote = args.remote_path
    local = args.local_file or os.path.basename(remote)
    s = socket.socket(); s.connect((args.ip, args.port))
    s.sendall(f"GET {remote}\r\n".encode())
    header = s.recv(32).decode()
    if not header.startswith('SIZE '):
        print('ESP32 error:', header.strip()); s.close(); return
    size = int(header.split()[1])
    print(f"Receiving {remote} ({size} bytes) -> {local}")
    received = 0
    with open(local, 'wb') as f:
        while received < size:
            chunk = s.recv(min(CHUNK_SZ, size - received))
            if not chunk: break
            f.write(chunk)
            received += len(chunk)
            print_progress(received, size)
    sys.stdout.write('\n')
    s.close()
    print(f"Saved to {local}")


def cmd_format(args):
    req = f"FORMAT".encode()
    print(tcp_send_recv(args.ip, args.port, req).strip())


def main():
    p = argparse.ArgumentParser(description="SPIFFS utility: tree, copy, listen, add, del, get, format")
    p.add_argument('ip', help="ESP32 IP")
    p.add_argument('port', type=int, help="ESP32 TCP port")

    sub = p.add_subparsers(dest='cmd', required=True)

    sp = sub.add_parser('tree', help="рекурсивно вывести папки")
    sp.add_argument('remote_dir', help="каталог на SPIFFS")
    sp.set_defaults(func=cmd_tree)

    sp = sub.add_parser('listen', help="список файлов в папке")
    sp.add_argument('remote_dir', help="каталог на SPIFFS")
    sp.set_defaults(func=cmd_listen)

    sp = sub.add_parser('copy', help="загрузить файл в SPIFFS")
    sp.add_argument('local_file', help="путь к локальному файлу")
    sp.add_argument('remote_dir', help="директория на SPIFFS")
    sp.set_defaults(func=cmd_copy)

    sp = sub.add_parser('add', help="создать папку на SPIFFS")
    sp.add_argument('target', help="путь на SPIFFS")
    sp.set_defaults(func=cmd_mkdir)

    sp = sub.add_parser('del', help="удалить файл/папку на SPIFFS")
    sp.add_argument('target', help="путь на SPIFFS")
    sp.set_defaults(func=cmd_del)

    sp = sub.add_parser('get', help="скачать файл из SPIFFS")
    sp.add_argument('remote_path', help="путь к файлу на SPIFFS")
    sp.add_argument('-o', '--local-file', dest='local_file',
                    help="куда сохранить (по умолчанию имя из пути)")
    sp.set_defaults(func=cmd_get)

    sp = sub.add_parser('format', help="отформатировать SPIFFS на устройстве")
    sp.set_defaults(func=cmd_format)

    args = p.parse_args()
    args.func(args)


if __name__ == '__main__':
    main()

