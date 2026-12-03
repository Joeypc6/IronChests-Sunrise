"""Run with the Unix control socket of a fresh Iron Chests test world."""

import json
import socket
import sys
import time


def call(message):
    with socket.socket(socket.AF_UNIX) as connection:
        connection.settimeout(10)
        connection.connect(sys.argv[1])
        connection.sendall((message + "\n").encode())
        reply = json.loads(connection.makefile().readline())
    if reply.get("ok") is False or reply.get("error"):
        raise AssertionError((message, reply))
    return reply.get("result", reply)


def command(text):
    call("chat /" + text)
    call("wait 8")
    return call("messages 1")


def attempt_upgrade(x):
    call(f"tp {x + 0.5} 100 2.5")
    call("select 1")
    call(f"look-at block {x} 100 0")
    call(f"interact {x} 100 0")
    call("wait 8")


def assert_unchanged(x, lock_x):
    assert "minecraft:chest" in json.dumps(call(f"block {x} 100 0"))
    assert "minecraft:oak_log" in json.dumps(command(f"data get block {x} 100 0 Items"))
    assert "minecraft:tripwire_hook" in json.dumps(command(f"data get block {lock_x} 100 0 lock"))
    held = call("inventory")["held"]
    assert "ironchest:wood_iron_upgrade" in json.dumps(held), held


def run():
    deadline = time.monotonic() + 130
    while time.monotonic() < deadline:
        try:
            status = call("status")
            if status.get("player") and status.get("screen") == "playing":
                break
        except OSError:
            pass
        time.sleep(1)
    else:
        raise AssertionError("Test world did not open")

    command("tp @s 0.5 100 2.5")
    call("wait 40")
    command("fill -1 99 -1 9 99 4 minecraft:stone")
    command("setblock 0 100 0 minecraft:chest[facing=north,type=single] strict")
    command("setblock 4 100 0 minecraft:chest[facing=north,type=left] strict")
    command("setblock 5 100 0 minecraft:chest[facing=north,type=right] strict")
    for x in (0, 4):
        command(f"item replace block {x} 100 0 container.0 with minecraft:oak_log 7")
    for x in (0, 5):
        command(f'data merge block {x} 100 0 {{lock:{{items:"minecraft:tripwire_hook"}}}}')
    command("clear @s")
    command("item replace entity @s hotbar.0 with ironchest:wood_iron_upgrade")
    command("gamemode survival")

    attempt_upgrade(0)
    assert_unchanged(0, 0)
    attempt_upgrade(4)
    assert_unchanged(4, 5)

    command("data remove block 0 100 0 lock")
    attempt_upgrade(0)
    assert "ironchest:iron_chest" in json.dumps(call("block 0 100 0"))
    assert "minecraft:oak_log" in json.dumps(command("data get block 0 100 0 Items"))
    assert "wood_iron_upgrade" not in json.dumps(call("inventory"))
    print("Survival upgrade checks passed for a locked chest, a partly locked pair, and an unlocked chest.")


if __name__ == "__main__":
    run()
