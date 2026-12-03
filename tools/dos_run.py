"""A tiny DOS/BIOS harness so the assembly programs can actually be run.

Unicorn emulates the 8086; this file supplies what a .COM program expects
from the machine: video memory at B800:0000, the interrupt vectors, and the
handful of INT 10h / INT 16h / INT 21h services the library uses.

Usage:  python3 tools/dos_run.py DSA_Kit/asm/001_video_hello_world.asm
"""

import os
import subprocess
import sys
import tempfile

from unicorn import (Uc, UC_ARCH_X86, UC_MODE_16, UC_HOOK_INTR,
                     UC_HOOK_MEM_UNMAPPED, UC_PROT_ALL)
from unicorn.x86_const import (UC_X86_REG_AX, UC_X86_REG_BX, UC_X86_REG_CX,
                               UC_X86_REG_DX, UC_X86_REG_SI, UC_X86_REG_DI,
                               UC_X86_REG_BP, UC_X86_REG_SP, UC_X86_REG_SS,
                               UC_X86_REG_DS, UC_X86_REG_ES, UC_X86_REG_CS,
                               UC_X86_REG_IP, UC_X86_REG_FLAGS)

MEM_SIZE = 0x110000
CODE_SEG = 0x1000
STUB_SEG = 0xF000
STUB_OFF = 0x0100
VIDEO = 0xB8000


class Machine:
    def __init__(self, image, keys=None, budget=3_000_000, ticks=False):
        self.uc = Uc(UC_ARCH_X86, UC_MODE_16)
        self.uc.mem_map(0, MEM_SIZE, UC_PROT_ALL)
        self.keys = list(keys if keys is not None else
                         [0x1E61, 0x3062, 0x2E63, 0x4800, 0x4D00, 0x5000,
                          0x4B00, 0x011B, 0x1C0D, 0x1E61, 0x1C0D])
        self.console = []
        self.pixels = {}
        self.mode = 3
        self.cursor = [0, 0]
        self.status = "running"
        self.stop_detail = ""
        self.budget = budget
        self.steps = 0
        self.ticks = 0
        self.want_ticks = ticks
        self.screen_dirty = False
        self.uc.hook_add(UC_HOOK_INTR, self.on_int)
        self.uc.hook_add(UC_HOOK_MEM_UNMAPPED, self.on_bad_mem)
        self.load(image)

    # ------------------------------------------------------------------ setup
    def stub(self):
        """Every vector points at its own little stub; 21h forwards to DOS."""
        for number in range(256):
            offset = STUB_OFF + number * 4
            self.write16(0, number * 4, offset)
            self.write16(0, number * 4 + 2, STUB_SEG)
            body = b"\xcd\xfe\xcf" if number == 0x21 else b"\xcf"   # iret
            self.uc.mem_write(STUB_SEG * 16 + offset, body)

    def load(self, image):
        self.stub()
        self.uc.mem_write(VIDEO, b"\x20\x07" * (80 * 25))   # blank screen
        self.uc.mem_write(CODE_SEG * 16 + 0x100, bytes(image))
        self.uc.mem_write(CODE_SEG * 16 + 0x90, b"\x0d\x0a$")   # PSP tail
        reg = self.uc.reg_write
        reg(UC_X86_REG_CS, CODE_SEG)
        reg(UC_X86_REG_DS, CODE_SEG)
        reg(UC_X86_REG_ES, CODE_SEG)
        reg(UC_X86_REG_SS, CODE_SEG)
        reg(UC_X86_REG_IP, 0x100)
        reg(UC_X86_REG_SP, 0xFFFE)
        for name in (UC_X86_REG_AX, UC_X86_REG_BX, UC_X86_REG_CX,
                     UC_X86_REG_DX, UC_X86_REG_SI, UC_X86_REG_DI,
                     UC_X86_REG_BP):
            reg(name, 0)

    # ----------------------------------------------------------------- memory
    def read(self, seg, off, count):
        return self.uc.mem_read(((seg << 4) + off) & 0xFFFFF, count)

    def write(self, seg, off, data):
        self.uc.mem_write(((seg << 4) + off) & 0xFFFFF, data)

    def write16(self, seg, off, value):
        self.write(seg, off, (value & 0xFFFF).to_bytes(2, "little"))

    def reg(self, name):
        return self.uc.reg_read(name) & 0xFFFF

    def set(self, name, value):
        self.uc.reg_write(name, value & 0xFFFF)

    # ------------------------------------------------------------------- runs
    def timer_hooked(self):
        return self.vector_changed(0x1C)

    def run(self, step=50_000):
        """Run in slices so a hooked timer can be ticked between them."""
        if not self.want_ticks and not self.timer_hooked():
            try:
                self.uc.emu_start((self.reg(UC_X86_REG_CS) << 4) + self.reg(UC_X86_REG_IP),
                                  0, count=self.budget)
            except Exception as error:                  # noqa: BLE001
                self.status = "fault"
                self.stop_detail = str(error).splitlines()[0]
            if self.status == "running":
                self.status = "timeout"
                self.stop_detail = "instruction budget used up"
            return self
        while self.status == "running" and self.steps < self.budget:
            start = (self.reg(UC_X86_REG_CS) << 4) + self.reg(UC_X86_REG_IP)
            try:
                self.uc.emu_start(start, 0, count=step)
            except Exception as error:                  # noqa: BLE001
                self.status = "fault"
                self.stop_detail = str(error).splitlines()[0]
                break
            self.steps += step
            if self.status != "running":
                break
            if self.timer_hooked():
                self.raise_interrupt(0x1C)
        if self.status == "running":
            self.status = "timeout"
            self.stop_detail = "instruction budget used up"
        return self

    # ------------------------------------------------------------------ hooks
    def on_bad_mem(self, uc, access, address, size, value, user):
        self.status = "fault"
        self.stop_detail = "unmapped memory at 0x%05X" % address
        uc.emu_stop()
        return False

    def raise_interrupt(self, number):
        """Push a return frame and jump to the handler, like the CPU does."""
        vector = self.read(0, number * 4, 4)
        off = int.from_bytes(vector[:2], "little")
        seg = int.from_bytes(vector[2:], "little")
        if seg == 0 and off == 0:
            return
        sp = (self.reg(UC_X86_REG_SP) - 6) & 0xFFFF
        ss = self.reg(UC_X86_REG_SS)
        self.write16(ss, sp, self.reg(UC_X86_REG_IP))            # iret pops this first
        self.write16(ss, (sp + 2) & 0xFFFF, self.reg(UC_X86_REG_CS))
        self.write16(ss, (sp + 4) & 0xFFFF,
                     (self.reg(UC_X86_REG_FLAGS) & 0xFFFF) | 0x0200)
        self.set(UC_X86_REG_SP, sp)
        self.set(UC_X86_REG_CS, seg)
        self.set(UC_X86_REG_IP, off)

    def vector_changed(self, number):
        entry = self.read(0, number * 4, 4)
        return (int.from_bytes(entry[2:], "little"),
                int.from_bytes(entry[:2], "little")) != (STUB_SEG, STUB_OFF + number * 4)

    def on_int(self, uc, number, user):
        if number == 0xFE:                 # the stub's private "do DOS work" interrupt
            self.dos()
        elif number == 0x21:
            if self.vector_changed(0x21):
                self.raise_interrupt(0x21)   # let the program's own handler chain
            else:
                self.dos()
        elif number == 0x10:
            self.bios_video()
        elif number == 0x16:
            self.bios_keyboard()
        elif number == 0x1A:
            self.bios_time()
        elif number == 0x20:
            self.finish("exit")
        else:
            self.raise_interrupt(number)

    def finish(self, status):
        self.status = status
        self.uc.emu_stop()

    # -------------------------------------------------------------- services
    def take_key(self):
        return self.keys.pop(0) if self.keys else None

    def dos(self):
        ah = self.reg(UC_X86_REG_AX) >> 8
        al = self.reg(UC_X86_REG_AX) & 0xFF
        dx = self.reg(UC_X86_REG_DX)
        ds = self.reg(UC_X86_REG_DS)
        if ah == 0x09:
            data = b""
            for i in range(4096):
                byte = self.read(ds, dx + i, 1)[0]
                if byte == 0x24:
                    break
                data += bytes([byte])
            self.console.append(data.decode("latin-1"))
        elif ah == 0x02:
            self.console.append(chr(dx & 0xFF))
        elif ah == 0x01:
            key = self.take_key()
            if key is None:
                self.finish("waiting for a key")
                return
            self.set(UC_X86_REG_AX, (self.reg(UC_X86_REG_AX) & 0xFF00) | (key & 0xFF))
        elif ah == 0x0A:
            buffer = self.read(ds, dx, 2)
            room = max(0, buffer[0] - 1)
            line = ""
            while room:
                key = self.take_key()
                if key is None:
                    break
                char = key & 0xFF
                if char in (0x0D, 0x0A):
                    break
                line += chr(char)
                room -= 1
            self.write(ds, dx + 2, line.encode("latin-1"))
            self.write(ds, dx + 1, bytes([len(line)]))
        elif ah == 0x2A:
            self.set(UC_X86_REG_CX, 2026)
            self.set(UC_X86_REG_DX, (11 << 8) | 30)
            self.set(UC_X86_REG_AX, 0x0000)
        elif ah == 0x2C:
            self.set(UC_X86_REG_CX, (12 << 8) | 0)
            self.set(UC_X86_REG_DX, 0x0000)
        elif ah == 0x30:
            self.set(UC_X86_REG_AX, 0x0005)
        elif ah == 0x19:
            self.set(UC_X86_REG_AX, (self.reg(UC_X86_REG_AX) & 0xFF00) | 2)
        elif ah == 0x25:
            self.write(0, al * 4, bytes([dx & 0xFF, dx >> 8,
                                         self.reg(UC_X86_REG_DS) & 0xFF,
                                         self.reg(UC_X86_REG_DS) >> 8]))
        elif ah == 0x35:
            entry = self.read(0, al * 4, 4)
            self.set(UC_X86_REG_BX, int.from_bytes(entry[:2], "little"))
            self.set(UC_X86_REG_ES, int.from_bytes(entry[2:], "little"))
        elif ah == 0x4C:
            self.finish("exit")
        # anything else: pretend DOS accepted it

    def screen_row(self, row):
        return self.read(VIDEO >> 4, row * 160, 160)

    def put_char(self, char, attr, row, col):
        self.write(VIDEO >> 4, (row * 80 + col) * 2, bytes([char & 0xFF, attr & 0xFF]))

    def bios_video(self):
        ax = self.reg(UC_X86_REG_AX)
        ah, al = ax >> 8, ax & 0xFF
        bx = self.reg(UC_X86_REG_BX)
        cx = self.reg(UC_X86_REG_CX)
        dx = self.reg(UC_X86_REG_DX)
        if ah == 0x00:
            self.mode = al
            if al in (0x03, 0x02, 0x07):
                self.uc.mem_write(VIDEO, b"\x20\x07" * (80 * 25))
            else:
                self.uc.mem_write(0xA0000, b"\x00" * (320 * 200))
                self.pixels.clear()
            self.cursor = [0, 0]
        elif ah == 0x02:
            self.cursor = [(dx >> 8) & 0xFF, dx & 0xFF]
        elif ah == 0x03:
            self.set(UC_X86_REG_DX, (self.cursor[0] << 8) | self.cursor[1])
            self.set(UC_X86_REG_CX, 0x0607)
        elif ah == 0x05:
            pass
        elif ah in (0x06, 0x07):
            top, left = (cx >> 8) & 0xFF, cx & 0xFF
            bottom, right = (dx >> 8) & 0xFF, dx & 0xFF
            attr = (bx >> 8) & 0xFF
            line = bytes([0x20, attr]) * (right - left + 1)
            for row in range(top, bottom + 1):
                self.write(VIDEO >> 4, (row * 80 + left) * 2, line)
        elif ah in (0x09, 0x0A):
            attr = bx & 0xFF if ah == 0x09 else 0x07
            count = max(1, cx)
            row, col = self.cursor
            for _ in range(count):
                if col < 80 and row < 25:
                    self.put_char(al, attr, row, col)
                col += 1
        elif ah == 0x0E:
            row, col = self.cursor
            self.put_char(al, bx & 0xFF or 0x07, row, col)
            self.cursor = [row + (col + 1) // 80, (col + 1) % 80]
        elif ah == 0x0C:
            for _ in range(max(1, cx)):
                self.pixels[(dx & 0xFFFF, self.reg(UC_X86_REG_CX) & 0xFFFF)] = al
        elif ah == 0x0D:
            value = self.pixels.get((cx, dx), 0)
            self.set(UC_X86_REG_AX, (self.reg(UC_X86_REG_AX) & 0xFF00) | value)
        elif ah == 0x0F:
            self.set(UC_X86_REG_AX, (80 << 8) | self.mode)
            self.set(UC_X86_REG_BX, self.reg(UC_X86_REG_BX) & 0xFF00)
        elif ah == 0x10:
            pass
        elif ah == 0x13:
            count = cx
            source = (self.reg(UC_X86_REG_ES) << 4) + self.reg(UC_X86_REG_BP)
            data = bytes(self.uc.mem_read(source, count * (2 if al & 2 else 1)))
            row, col = (dx >> 8) & 0xFF, dx & 0xFF
            if al & 2:
                pairs = [(data[i], data[i + 1]) for i in range(0, len(data), 2)]
            else:
                pairs = [(byte, bx & 0xFF) for byte in data]
            for char, attr in pairs:
                if char == 0x0D:
                    row, col = row + 1, 0
                    continue
                if char == 0x0A:
                    continue
                if col < 80 and row < 25:
                    self.put_char(char, attr, row, col)
                col += 1
            if al & 1:
                self.cursor = [row, col]

    def bios_keyboard(self):
        ah = self.reg(UC_X86_REG_AX) >> 8
        if ah in (0x00, 0x10):
            key = self.take_key()
            if key is None:
                self.finish("waiting for a key")
                return
            self.set(UC_X86_REG_AX, key)
        elif ah in (0x01, 0x11):
            if self.keys:
                self.set(UC_X86_REG_AX, self.keys[0])
                flags = self.reg(UC_X86_REG_FLAGS) & ~0x40
            else:
                flags = self.reg(UC_X86_REG_FLAGS) | 0x40
            self.set(UC_X86_REG_FLAGS, flags)
        elif ah in (0x02, 0x12):
            self.set(UC_X86_REG_AX, self.reg(UC_X86_REG_AX) & 0xFF00)

    def bios_time(self):
        ah = self.reg(UC_X86_REG_AX) >> 8
        if ah == 0x00:
            self.ticks += 1
            self.set(UC_X86_REG_CX, 0x0018)
            self.set(UC_X86_REG_DX, 0x1234)
            self.set(UC_X86_REG_AX, (self.reg(UC_X86_REG_AX) & 0xFF00) | 0)
        elif ah == 0x02:
            self.set(UC_X86_REG_CX, (12 << 8) | 0)
            self.set(UC_X86_REG_DX, (0 << 8) | 0)

    # ---------------------------------------------------------------- results
    def screen_text(self):
        rows = []
        for row in range(25):
            data = self.screen_row(row)
            line = "".join(chr(data[i]) if 32 <= data[i] < 127 else " "
                           for i in range(0, 160, 2))
            rows.append(line.rstrip())
        while rows and not rows[-1]:
            rows.pop()
        return "\n".join(rows)

    def attrs(self):
        out = []
        for row in range(25):
            data = self.screen_row(row)
            out.append([data[i + 1] for i in range(0, 160, 2)])
        return out

    def output(self):
        return "".join(self.console)


def assemble(source):
    """nasm -f bin the file and return the bytes (NASM env var or PATH)."""
    nasm = os.environ.get("NASM") or "nasm"
    folder = tempfile.mkdtemp(prefix="asm_run_")
    target = os.path.join(folder, "run.com")
    done = subprocess.run([nasm, "-f", "bin", "-o", target, source],
                          capture_output=True, text=True)
    if done.returncode != 0:
        raise RuntimeError(done.stderr.strip() or "nasm failed")
    with open(target, "rb") as handle:
        return handle.read()


def run_program(path, keys=None):
    if path.endswith(".asm"):
        image = assemble(path)
        with open(path, encoding="utf-8", errors="ignore") as handle:
            source = handle.read()
        ticks = "0x1C*4" in source or "timer" in source.lower()
    else:
        with open(path, "rb") as handle:
            image = handle.read()
        ticks = True
    machine = Machine(image, keys=keys, ticks=ticks).run()
    return machine


if __name__ == "__main__":
    program = sys.argv[1]
    result = run_program(program)
    print("status : %s %s" % (result.status, result.stop_detail))
    print("steps  : %d" % result.steps)
    print("--- console ---")
    print(result.output())
    print("--- screen ---")
    print(result.screen_text())
