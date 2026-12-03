"""Build the assembly template library in DSA_Kit/asm/.

Every program is a complete NASM .COM program in the style used in the course:
    [org 0x100] / jmp start / data / start: ... int 0x21
Each one is standalone, commented, and starts with a "; KEYWORDS:" line that
asm_catalog.py reads for routing.

Usage:  python3 tools/build_asm.py
"""

import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = os.path.join(BASE, "DSA_Kit", "asm")

# Each entry: slug, title, keywords, body (the part after the header comment).
PROGRAMS = []


PRINT = r"""
print_num:                       ; AX = number, prints decimal
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
"""


def add(slug, title, keywords, body):
    PROGRAMS.append((slug, title, keywords, body.strip("\n")))


# ---------------------------------------------------------------- video memory
add("001_video_hello_world", "Hello World written straight into video memory",
    "display memory hello world video memory direct b800 string write",
    r"""
[org 0x100]
jmp start

msg:  db 'Hello World', 0        ; the text, 0 marks the end
attr: db 0x07                    ; white on black

start:
    mov ax, 0xB800               ; colour text video memory
    mov es, ax                   ; ES points at it
    mov si, msg                  ; SI walks the string
    xor di, di                   ; DI walks the screen (top left)
next_char:
    lodsb                        ; AL = [DS:SI], SI = SI + 1
    cmp al, 0                    ; end of string?
    je done
    mov ah, [attr]               ; AH = colour byte
    stosw                        ; [ES:DI] = AX, DI = DI + 2
    jmp next_char
done:
    mov ax, 0x4C00               ; DOS: terminate program
    int 0x21
""")

add("002_video_centered_name", "Name printed in the middle of the screen",
    "display memory centered name middle screen video",
    r"""
[org 0x100]
jmp start

name: db 'ASMAD NADEEM', 0
row:  dw 12                      ; middle row of a 25 row screen
col:  dw 34                      ; roughly the middle column

start:
    mov ax, 0xB800
    mov es, ax
    mov ax, [row]                ; DI = row * 160 + col * 2
    mov bx, 160
    mul bx
    mov di, ax
    mov ax, [col]
    shl ax, 1
    add di, ax

    mov si, name
    mov ah, 0x0E                 ; yellow on black
next_char:
    lodsb
    cmp al, 0
    je done
    stosw
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
""")

add("003_video_colour_each_letter", "Each letter printed with a different colour",
    "display memory colour attribute each letter colours rainbow",
    r"""
[org 0x100]
jmp start

msg:   db 'COLOURFUL', 0
pal:   db 0x0A, 0x0B, 0x0C, 0x0D, 0x0E, 0x0F, 0x04, 0x06, 0x02
index: db 0

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov si, msg
next_char:
    lodsb
    cmp al, 0
    je done
    mov bl, [index]              ; pick the next colour
    xor bh, bh
    mov ah, [pal + bx]
    stosw
    inc byte [index]
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
""")

add("004_video_vowels_highlight", "Vowels shown in red, consonants in white",
    "display memory vowels highlight red consonants string",
    r"""
[org 0x100]
jmp start

msg: db 'COMPUTER ARCHITECTURE AND ASSEMBLY', 0

start:
    mov ax, 0xB800
    mov es, ax
    mov si, msg
    xor di, di
next_char:
    lodsb
    cmp al, 0
    je done
    mov ah, 0x07                 ; default: white
    cmp al, 'A'
    je vowel
    cmp al, 'E'
    je vowel
    cmp al, 'I'
    je vowel
    cmp al, 'O'
    je vowel
    cmp al, 'U'
    je vowel
    jmp print
vowel:
    mov ah, 0x4F                 ; white on red
print:
    stosw
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
""")

add("005_video_reverse_string", "String printed backwards on the screen",
    "display memory reverse string backwards video",
    r"""
[org 0x100]
jmp start

msg: db 'ASSEMBLY', 0

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov si, msg
    xor cx, cx                   ; CX = length
count:
    cmp byte [si], 0
    je show
    inc cx
    inc si
    jmp count
show:
    dec si                       ; SI now points at the last character
    mov ah, 0x0F
next_char:
    mov al, [si]
    stosw
    dec si
    loop next_char
    mov ax, 0x4C00
    int 0x21
""")

add("006_video_diagonal_text", "Word written down the diagonal of the screen",
    "display memory diagonal text video position",
    r"""
[org 0x100]
jmp start

msg: db 'DIAGONAL', 0

start:
    mov ax, 0xB800
    mov es, ax
    mov si, msg
    xor di, di
    mov ah, 0x0A
next_char:
    lodsb
    cmp al, 0
    je done
    stosw                        ; one character
    add di, 160                  ; next row, one column further right
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
""")

add("007_video_vertical_text", "Word written straight down one column",
    "display memory vertical text column video",
    r"""
[org 0x100]
jmp start

msg: db 'VERTICAL', 0

start:
    mov ax, 0xB800
    mov es, ax
    mov si, msg
    mov di, 80                   ; column 40, row 0
    mov ah, 0x0B
next_char:
    lodsb
    cmp al, 0
    je done
    stosw
    add di, 158                  ; skip to the same column one row lower
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
""")

add("008_video_rectangle_border", "Rectangle drawn with border characters",
    "display memory rectangle border box draw outline",
    r"""
[org 0x100]
jmp start

attr: db 0x0F
width:  dw 40                    ; characters wide (including corners)
height: dw 10                    ; rows tall

start:
    mov ax, 0xB800
    mov es, ax
    call draw_top
    call draw_sides
    call draw_bottom
    mov ax, 0x4C00
    int 0x21

draw_top:                        ; top edge: +---+
    xor di, di
    mov al, '+'
    mov ah, [attr]
    stosw
    mov cx, [width]
    sub cx, 2
    mov al, '-'
top_loop:
    stosw
    loop top_loop
    mov al, '+'
    stosw
    ret

draw_sides:                      ; both vertical edges
    mov cx, [height]
    sub cx, 2
    mov di, 160                  ; second row, first column
side_loop:
    mov al, '|'
    mov ah, [attr]
    stosw                        ; left edge, DI = DI + 2
    mov ax, [width]
    shl ax, 1                    ; width in bytes
    sub ax, 4
    add di, ax                   ; DI now at the last column of the row
    mov al, '|'
    mov ah, [attr]
    stosw                        ; right edge, DI = start of row + width*2
    mov ax, [width]
    shl ax, 1
    neg ax
    add ax, 160                  ; jump to the start of the next row
    add di, ax
    loop side_loop
    ret

draw_bottom:                     ; bottom edge
    mov ax, [height]
    dec ax
    mov bx, 160
    mul bx
    mov di, ax
    mov al, '+'
    mov ah, [attr]
    stosw
    mov cx, [width]
    sub cx, 2
    mov al, '-'
bottom_loop:
    stosw
    loop bottom_loop
    mov al, '+'
    stosw
    ret
""")

add("009_video_filled_rectangle", "Solid block of colour drawn in video memory",
    "display memory filled rectangle solid block colour area",
    r"""
[org 0x100]
jmp start

attr:   db 0x3E                  ; yellow on cyan
width:  dw 30
height: dw 8
row:    dw 5
col:    dw 20

start:
    mov ax, 0xB800
    mov es, ax
    mov ax, [row]
    mov bx, 160
    mul bx
    mov di, ax
    mov ax, [col]
    shl ax, 1
    add di, ax
    mov cx, [height]
row_loop:
    push cx
    push di
    mov cx, [width]
    mov al, ' '
    mov ah, [attr]
col_loop:
    stosw
    loop col_loop
    pop di
    add di, 160
    pop cx
    loop row_loop
    mov ax, 0x4C00
    int 0x21
""")

add("010_video_checkerboard", "Chess board pattern using two attributes",
    "display memory checkerboard chess pattern colours video",
    r"""
[org 0x100]
jmp start

light: db 0x70                   ; black on grey
dark:  db 0x07                   ; grey on black

start:
    mov ax, 0xB800
    mov es, ax
    mov cx, 25                   ; 25 rows
    xor di, di
row_loop:
    push cx
    mov cx, 80                   ; 80 columns
    mov bl, 0                    ; toggle per cell
col_loop:
    mov al, ' '
    test bl, 1
    jz use_light
    mov ah, [dark]
    jmp put
use_light:
    mov ah, [light]
put:
    stosw
    inc bl
    loop col_loop
    pop cx
    loop row_loop
    mov ax, 0x4C00
    int 0x21
""")

add("011_video_colour_bar", "Colour bar across the top of the screen",
    "display memory colour bar palette attributes video",
    r"""
[org 0x100]
jmp start

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov bl, 0                    ; background colour 0..15
next_block:
    mov ah, bl
    shl ah, 4                    ; background goes in the high nibble
    or ah, 0x0F                  ; bright white character
    mov cx, 5                    ; 5 cells per colour = 80 columns
inner:
    mov al, ' '
    stosw
    loop inner
    inc bl
    cmp bl, 16
    jb next_block
    mov ax, 0x4C00
    int 0x21
""")

add("012_video_blinking_text", "Blinking text using the attribute blink bit",
    "display memory blinking text blink attribute video",
    r"""
[org 0x100]
jmp start

msg: db 'BLINKING MESSAGE', 0

start:
    mov ax, 0xB800
    mov es, ax
    mov si, msg
    mov di, 160 * 10 + 60        ; row 10, column 30
    mov ah, 0x8E                 ; 0x80 = blink, 0x0E = yellow
next_char:
    lodsb
    cmp al, 0
    je done
    stosw
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
""")

add("013_video_number_single_digit", "One digit (5) shown on the screen",
    "display memory number digit video single",
    r"""
[org 0x100]
jmp start

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov al, '5'                  ; digit = number + '0'
    mov ah, 0x0F
    stosw
    mov al, '0'                  ; the digit below it, for comparison
    mov ah, 0x07
    stosw
    mov ax, 0x4C00
    int 0x21
""")

add("014_video_multidigit_number", "Two digit number split into characters",
    "display memory number multi digit divide by ten video",
    r"""
[org 0x100]
jmp start

number: dw 47

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov ax, [number]
    xor dx, dx
    mov bx, 10
    div bx                       ; AX = quotient, DX = remainder
    add al, '0'                  ; tens digit
    mov ah, 0x0E
    stosw
    mov al, dl
    add al, '0'                  ; units digit
    mov ah, 0x0E
    stosw
    mov ax, 0x4C00
    int 0x21
""")

add("015_video_hex_display", "A word printed as four hexadecimal digits",
    "display memory hexadecimal hex number digits video",
    r"""
[org 0x100]
jmp start

value: dw 0xBEEF
hexchars: db '0123456789ABCDEF'

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov bx, [value]
    mov cx, 4                    ; four nibbles
next_digit:
    rol bx, 4                    ; bring the top nibble to the bottom
    mov ax, bx
    and ax, 0x000F
    mov si, hexchars
    add si, ax
    mov al, [si]
    mov ah, 0x0A
    stosw
    loop next_digit
    mov ax, 0x4C00
    int 0x21
""")

add("016_video_binary_display", "A byte printed as eight binary digits",
    "display memory binary bits number video",
    r"""
[org 0x100]
jmp start

value: db 0xA5

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov bl, [value]
    mov cx, 8
next_bit:
    mov al, '0'
    test bl, 0x80                ; is the top bit set?
    jz put
    mov al, '1'
put:
    mov ah, 0x0B
    stosw
    shl bl, 1                    ; move the next bit up
    loop next_bit
    mov ax, 0x4C00
    int 0x21
""")

add("017_video_number_triangle", "Triangle of numbers, one more on each row",
    "display memory number triangle pattern video nested loops",
    r"""
[org 0x100]
jmp start

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov bx, 1                    ; the number to print next
    mov cx, 1                    ; numbers in this row
    xor bp, bp                   ; row index
row_loop:
    push cx                      ; keep the row size
    mov dx, cx                   ; DX counts down inside the row
print_row:
    mov ax, bx
    call print_two_digits
    inc bx
    dec dx
    jnz print_row
    pop cx
    inc bp
    mov ax, bp                   ; DI = row * 160 (left margin)
    mov dx, 160
    mul dx
    mov di, ax
    inc cx
    cmp cx, 5
    jbe row_loop
    mov ax, 0x4C00
    int 0x21

print_two_digits:                ; AX = 0..99, prints "dd" at [ES:DI]
    xor dx, dx
    mov cx, 10
    div cx                       ; AX = tens, DX = units
    add al, '0'
    mov ah, 0x0F
    stosw
    mov al, dl
    add al, '0'
    mov ah, 0x0F
    stosw
    ret
""")

add("018_video_ascii_table", "Printable ASCII characters with their code",
    "display memory ascii table characters codes video",
    r"""
[org 0x100]
jmp start

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov al, 32                   ; first printable character
    mov cx, 80                   ; one row of them
next_char:
    mov ah, 0x0E
    stosw
    inc al
    loop next_char
    mov ax, 0x4C00
    int 0x21
""")


# ------------------------------------------------------------ BIOS INT 10h
add("019_bios_print_string", "Whole string printed with INT 10h service 13h",
    "print string interrupt 10h bios write string teletype",
    r"""
[org 0x100]
jmp start

msg: db 'PRINTED WITH INT 10h, SERVICE 13h'
len: equ $ - msg

start:
    push ds
    pop es                       ; ES = DS, so ES:BP points at the string
    mov bp, msg                  ; BP = offset of the text
    mov cx, len                  ; CX = number of characters
    mov dx, 0x0A20               ; DH = row 10, DL = column 32
    mov bx, 0x001F               ; BH = page 0, BL = white on blue
    mov ax, 0x1300               ; write string, cursor not moved
    int 0x10
    mov ax, 0x4C00
    int 0x21
""")

add("020_bios_set_mode_clear", "Set 80x25 text mode, which clears the screen",
    "set video mode clear screen interrupt 10h mode 3",
    r"""
[org 0x100]
jmp start

start:
    mov ax, 0x0003               ; AH = 00h, AL = 03h  (80x25 colour text)
    int 0x10                     ; this also clears the screen
    mov ax, 0x1301               ; write string, move the cursor after it
    mov bx, 0x0007
    mov cx, 14
    mov dx, 0x0000
    mov bp, msg
    push cs
    pop es                       ; ES = CS, the string is in this segment
    int 0x10
    mov ax, 0x4C00
    int 0x21

msg: db 'CLEAN SCREEN!'
""")

add("021_bios_set_cursor", "Cursor moved to a chosen row and column",
    "set cursor position interrupt 10h row column",
    r"""
[org 0x100]
jmp start

row: db 12
col: db 35

start:
    mov ah, 0x02                 ; set cursor position
    mov bh, 0                    ; page 0
    mov dh, [row]
    mov dl, [col]
    int 0x10
    mov ah, 0x09                 ; write the character where the cursor is
    mov al, 'X'
    mov bl, 0x0E
    mov cx, 1
    int 0x10
    mov ax, 0x4C00
    int 0x21
""")

add("022_bios_get_cursor", "Read the cursor position, then print row and column",
    "get cursor position interrupt 10h read row column",
    r"""
[org 0x100]
jmp start

rtext: db 'Row = $'
ctext: db '  Column = $'

start:
    mov ah, 0x02                 ; first put the cursor somewhere known
    mov bh, 0
    mov dh, 9
    mov dl, 20
    int 0x10
    mov ah, 0x03                 ; now read it back: DH = row, DL = column
    mov bh, 0
    int 0x10
    push dx
    mov ah, 0x09
    mov dx, rtext
    int 0x21
    pop dx
    push dx
    mov al, dh                   ; row
    xor ah, ah
    call print_num
    mov ah, 0x09
    mov dx, ctext
    int 0x21
    pop dx
    mov al, dl                   ; column
    xor ah, ah
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("023_bios_write_char_attribute", "Character written with INT 10h and an attribute",
    "write character attribute interrupt 10h colour char",
    r"""
[org 0x100]
jmp start

start:
    mov ah, 0x09                 ; write char + attribute, cursor unchanged
    mov al, '*'
    mov bh, 0
    mov bl, 0x4E                 ; yellow on red
    mov cx, 10                   ; ten copies of it
    int 0x10
    mov ah, 0x02                 ; move the cursor below the stars
    mov bh, 0
    mov dh, 2
    mov dl, 0
    int 0x10
    mov ax, 0x4C00
    int 0x21
""")

add("024_bios_teletype", "Characters printed one by one with service 0Eh",
    "teletype output character interrupt 10h cursor moves",
    r"""
[org 0x100]
jmp start

msg: db 'TELE TYPE OUTPUT', 0

start:
    mov si, msg
next_char:
    lodsb
    cmp al, 0
    je done
    mov ah, 0x0E                 ; teletype: prints at the cursor, moves it
    mov bx, 0x0007
    int 0x10
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
""")

add("025_bios_clear_scroll", "Screen cleared with the scroll window service",
    "clear screen scroll window interrupt 10h ah 06",
    r"""
[org 0x100]
jmp start

start:
    mov ax, 0x0600               ; AH = 06h scroll up, AL = 00h blank the window
    mov bh, 0x1E                 ; blank cells become yellow on blue
    xor cx, cx                   ; top left  row 0, column 0
    mov dx, 0x184F               ; bottom right row 24, column 79
    int 0x10
    mov ax, 0x0200               ; cursor back to the top left
    xor dx, dx
    int 0x10
    mov ax, 0x4C00
    int 0x21
""")

add("026_bios_pixel_mode13", "Single pixel drawn in 320x200 graphics mode",
    "pixel graphics mode 13h interrupt 10h draw",
    r"""
[org 0x100]
jmp start

start:
    mov ax, 0x0013               ; 320x200, 256 colours
    int 0x10
    mov ah, 0x0C                 ; write a pixel
    mov al, 0x0F                 ; colour 15 (white)
    mov cx, 160                  ; X
    mov dx, 100                  ; Y
    int 0x10
    mov ah, 0x00                 ; wait for a key before closing the mode
    int 0x16
    mov ax, 0x0003               ; back to text mode
    int 0x10
    mov ax, 0x4C00
    int 0x21
""")

add("027_bios_line_mode13", "Straight line of pixels drawn in mode 13h",
    "line pixels graphics mode 13h loop draw",
    r"""
[org 0x100]
jmp start

start:
    mov ax, 0x0013
    int 0x10
    mov cx, 100                  ; first X
draw:
    mov ah, 0x0C
    mov al, 0x0A                 ; green
    mov dx, 100                  ; constant Y
    int 0x10
    inc cx
    cmp cx, 220
    jbe draw
    mov ah, 0x00
    int 0x16
    mov ax, 0x0003
    int 0x10
    mov ax, 0x4C00
    int 0x21
""")

add("028_bios_rectangle_mode13", "Filled rectangle drawn pixel by pixel",
    "rectangle graphics mode 13h filled pixels nested loops",
    r"""
[org 0x100]
jmp start

left:   dw 80
top:    dw 50
width:  dw 80
height: dw 40

start:
    mov ax, 0x0013
    int 0x10
    mov word [y], 0
row_loop:
    mov ax, [y]
    cmp ax, [height]
    jae finished
    mov word [x], 0
col_loop:
    mov ax, [x]
    cmp ax, [width]
    jae next_row
    mov cx, [left]
    add cx, ax
    mov dx, [top]
    add dx, [y]
    mov ah, 0x0C
    mov al, 0x0C                 ; light red
    int 0x10
    inc word [x]
    jmp col_loop
next_row:
    inc word [y]
    jmp row_loop
finished:
    mov ah, 0x00
    int 0x16
    mov ax, 0x0003
    int 0x10
    mov ax, 0x4C00
    int 0x21

x: dw 0
y: dw 0
""")

add("029_bios_colour_palette", "Colour bands drawn in graphics mode",
    "palette colours bands graphics mode 13h stripes",
    r"""
[org 0x100]
jmp start

start:
    mov ax, 0x0013
    int 0x10
    mov bl, 1                    ; colour number
    xor dx, dx                   ; DX = row
band_loop:
    mov cx, 0                    ; CX = column
pixel_loop:
    mov ah, 0x0C
    mov al, bl
    int 0x10
    inc cx
    cmp cx, 320
    jb pixel_loop
    inc dx
    cmp dx, 200
    jae done
    mov ax, dx
    and ax, 0x0020               ; change colour every 32 rows
    jz band_loop
    inc bl
    cmp bl, 16
    jb band_loop
    mov bl, 1
    jmp band_loop
done:
    mov ah, 0x00
    int 0x16
    mov ax, 0x0003
    int 0x10
    mov ax, 0x4C00
    int 0x21
""")

add("030_bios_scroll_window", "Lines printed, then the window scrolled up",
    "scroll window interrupt 10h lines text window",
    r"""
[org 0x100]
jmp start

lines: db 'LINE ONE', 13, 10, 'LINE TWO', 13, 10, 'LINE THREE', 13, 10, '$'
msg:   db 'Now the window scrolls up by one line', 13, 10, '$'

start:
    mov ah, 0x09
    mov dx, lines
    int 0x21
    mov ah, 0x06                 ; scroll the window up by one line
    mov al, 1
    mov bh, 0x07
    mov cx, 0x0000               ; top left  row 0, col 0
    mov dx, 0x0A4F               ; bottom right row 10, col 79
    int 0x10
    mov ah, 0x09
    mov dx, msg
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("031_bios_print_string_attr", "String printed with its own colour byte",
    "print string attribute interrupt 10h colour message",
    r"""
[org 0x100]
jmp start

msg: db 'COLOURED WITH ONE INTERRUPT'
len: equ $ - msg

start:
    push ds
    pop es                       ; ES:BP must point at the string, not video
    mov bp, msg
    mov cx, len
    mov dx, 0x0C20               ; row 12, column 32
    mov bx, 0x002E               ; yellow on green
    mov ax, 0x1301               ; write string and move the cursor
    int 0x10
    mov ax, 0x4C00
    int 0x21
""")

add("032_bios_rainbow_text", "Same string printed in eight different colours",
    "rainbow colours interrupt 10h repeated text attributes",
    r"""
[org 0x100]
jmp start

msg: db 'RAINBOW'
len: equ $ - msg
pal: db 0x0C, 0x0E, 0x0A, 0x0B, 0x09, 0x0D, 0x0F, 0x0C

start:
    push ds
    pop es                       ; ES:BP must point at the string
    xor si, si                   ; SI counts rows
row_loop:
    mov bp, msg
    mov cx, len
    mov dx, si
    shl dx, 8
    add dx, 0x20                 ; row = SI, column 32
    mov bl, [pal + si]
    mov bh, 0
    mov ax, 0x1301
    int 0x10
    inc si
    cmp si, 8
    jb row_loop
    mov ax, 0x4C00
    int 0x21
""")

add("033_bios_hello_int10", "Hello World through the keyboard/video services",
    "hello world interrupt 10h bios print string simple",
    r"""
[org 0x100]
jmp start

msg: db 'HELLO WORLD (BIOS)'
len: equ $ - msg

start:
    mov ax, 0x0003
    int 0x10
    mov bp, msg
    mov cx, len
    mov dx, 0x0825
    mov bx, 0x000F
    mov ax, 0x1300
    int 0x10
    mov ah, 0x02                 ; put the cursor under the message
    mov bh, 0
    mov dx, 0x0A00
    int 0x10
    mov ax, 0x4C00
    int 0x21
""")

add("034_bios_write_at_cursor", "Character written at the cursor, then cursor moved",
    "write character cursor interrupt 10h service 0a",
    r"""
[org 0x100]
jmp start

start:
    mov ah, 0x02
    mov bh, 0
    mov dh, 15
    mov dl, 10
    int 0x10
    mov ah, 0x0A                 ; write one character at the cursor
    mov al, '#'
    mov bh, 0
    mov cx, 5                    ; this many characters
    int 0x10
    mov ax, 0x4C00
    int 0x21
""")


# --------------------------------------------------- keyboard (INT 16h) / DOS
add("035_keyboard_read_key", "Wait for a key and print the character",
    "keyboard read key interrupt 16h wait keypress character",
    r"""
[org 0x100]
jmp start

prompt: db 'Press any key: $'

start:
    mov ah, 0x09                 ; DOS: print the prompt
    mov dx, prompt
    int 0x21
    mov ah, 0x00                 ; BIOS: wait for a key (AL = ASCII)
    int 0x16
    mov dl, al                   ; echo the key back
    mov ah, 0x02
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("036_keyboard_check_key", "Check whether a key is waiting, without waiting",
    "keyboard check key non blocking interrupt 16h status",
    r"""
[org 0x100]
jmp start

yesmsg: db 'A key is waiting$'
nomsg:  db 'No key pressed$'

start:
    mov ah, 0x01                 ; BIOS: key ready? ZF = 1 means no
    int 0x16
    jz nothing
    mov dx, yesmsg
    jmp print
nothing:
    mov dx, nomsg
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("037_keyboard_arrow_keys", "Read arrow keys and say which one was pressed",
    "arrow keys extended scan code interrupt 16h up down left right",
    r"""
[org 0x100]
jmp start

up:    db 'UP$'
down:  db 'DOWN$'
left:  db 'LEFT$'
right: db 'RIGHT$'
other: db 'NOT AN ARROW$'

start:
    mov ah, 0x00                 ; AH comes back as the scan code
    int 0x16
    cmp ah, 0x48
    je is_up
    cmp ah, 0x50
    je is_down
    cmp ah, 0x4B
    je is_left
    cmp ah, 0x4D
    je is_right
    mov dx, other
    jmp print
is_up:
    mov dx, up
    jmp print
is_down:
    mov dx, down
    jmp print
is_left:
    mov dx, left
    jmp print
is_right:
    mov dx, right
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("038_keyboard_echo_until_esc", "Every typed key is echoed until Escape",
    "echo keys until escape interrupt 16h loop keyboard",
    r"""
[org 0x100]
jmp start


start:
next_key:
    mov ah, 0x00                 ; wait for a key
    int 0x16
    cmp al, 27                   ; Escape?
    je done
    mov dl, al
    mov ah, 0x02                 ; print it
    int 0x21
    jmp next_key
done:
    mov ax, 0x4C00
    int 0x21
""")

add("039_keyboard_count_keys", "Count how many keys are pressed before Escape",
    "count keys until escape counter interrupt 16h keyboard",
    r"""
[org 0x100]
jmp start

msg: db 'Keys pressed: $'

start:
    xor bl, bl                   ; BL = counter
next_key:
    mov ah, 0x00
    int 0x16
    cmp al, 27
    je done
    inc bl
    jmp next_key
done:
    mov ah, 0x09
    mov dx, msg
    int 0x21
    xor bh, bh
    mov ax, bx                   ; AX = counter for print_num
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:                       ; AX = number, prints it in decimal
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
""")

add("040_keyboard_password", "Password typed with stars shown instead of letters",
    "password input stars echo interrupt 16h keyboard hidden",
    r"""
[org 0x100]
jmp start

start:
    xor cx, cx                   ; CX = number of characters typed
next_key:
    mov ah, 0x00
    int 0x16
    cmp al, 13                   ; Enter ends the password
    je done
    cmp al, 8                    ; backspace?
    jne store
    cmp cx, 0
    je next_key
    dec cx                       ; remove one star from the screen
    mov ah, 0x02
    mov dl, 8
    int 0x21
    mov ah, 0x02
    mov dl, ' '
    int 0x21
    mov ah, 0x02
    mov dl, 8
    int 0x21
    jmp next_key
store:
    push ax
    inc cx
    mov ah, 0x02
    mov dl, '*'
    int 0x21
    pop ax
    jmp next_key
done:
    mov ax, 0x4C00
    int 0x21
""")

add("041_keyboard_menu", "Menu that acts on the number key pressed",
    "menu choice keyboard interrupt 16h options select",
    r"""
[org 0x100]
jmp start

menu:  db 13, 10, '1 - say hello', 13, 10, '2 - say bye', 13, 10, '3 - exit', 13, 10, '$'
hello: db 13, 10, 'HELLO$'
bye:   db 13, 10, 'BYE$'

start:
    mov ah, 0x09
    mov dx, menu
    int 0x21
    mov ah, 0x00
    int 0x16
    cmp al, '1'
    je say_hello
    cmp al, '2'
    je say_bye
    cmp al, '3'
    je done
    jmp start
say_hello:
    mov dx, hello
    jmp print
say_bye:
    mov dx, bye
print:
    mov ah, 0x09
    int 0x21
done:
    mov ax, 0x4C00
    int 0x21
""")

add("042_keyboard_move_char", "Move a character around with the arrow keys",
    "move character arrows video memory keyboard game",
    r"""
[org 0x100]
jmp start

start:
    mov ax, 0xB800
    mov es, ax
    mov di, 160 * 12 + 80        ; middle of the screen
    mov al, '#'
    mov ah, 0x0F
    stosw
    sub di, 2                    ; keep DI on the character
next_key:
    mov ah, 0x00
    int 0x16
    cmp ah, 0x48                 ; up
    je go_up
    cmp ah, 0x50                 ; down
    je go_down
    cmp ah, 0x4B                 ; left
    je go_left
    cmp ah, 0x4D                 ; right
    je go_right
    cmp al, 27                   ; Escape quits
    je done
    jmp next_key
go_up:
    sub di, 160
    jmp redraw
go_down:
    add di, 160
    jmp redraw
go_left:
    sub di, 2
    jmp redraw
go_right:
    add di, 2
redraw:
    mov ax, 0xB800
    mov es, ax
    mov al, '#'
    mov ah, 0x0F
    stosw
    sub di, 2
    jmp next_key
done:
    mov ax, 0x4C00
    int 0x21
""")

add("043_keyboard_uppercase", "Typed letters converted to capitals on the screen",
    "uppercase convert typed letters keyboard interrupt 16h",
    r"""
[org 0x100]
jmp start

start:
next_key:
    mov ah, 0x00
    int 0x16
    cmp al, 27
    je done
    cmp al, 'a'
    jb show
    cmp al, 'z'
    ja show
    sub al, 32                   ; lower case -> upper case
show:
    mov dl, al
    mov ah, 0x02
    int 0x21
    jmp next_key
done:
    mov ax, 0x4C00
    int 0x21
""")

add("044_keyboard_scancode", "Print the scan code of the key pressed, in hex",
    "scan code hex keyboard interrupt 16h key code",
    r"""
[org 0x100]
jmp start

hexchars: db '0123456789ABCDEF'

start:
    mov ah, 0x00                 ; AH = scan code
    int 0x16
    mov bl, ah
    mov dl, ' '
    mov ah, 0x02
    int 0x21
    mov cx, 2                    ; two hex digits
next_digit:
    rol bl, 4
    mov al, bl
    and al, 0x0F
    mov ah, 0
    mov si, ax
    mov dl, [hexchars + si]
    push ax
    mov ah, 0x02
    int 0x21
    pop ax
    loop next_digit
    mov ax, 0x4C00
    int 0x21
""")

add("045_dos_print_string", "Message printed with DOS service 09h",
    "print string dos interrupt 21h service 09 dollar terminated",
    r"""
[org 0x100]
jmp start

msg: db 'PRINTED WITH INT 21h, SERVICE 09h', 13, 10, '$'

start:
    mov ah, 0x09                 ; DOS: print a $-terminated string
    mov dx, msg
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("046_dos_print_char", "One character printed with DOS service 02h",
    "print character dos interrupt 21h service 02 char",
    r"""
[org 0x100]
jmp start

start:
    mov ah, 0x02                 ; DOS: print one character in DL
    mov dl, 'A'
    int 0x21
    mov dl, 'B'
    int 0x21
    mov dl, 'C'
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("047_dos_read_string", "Read a line of text with DOS service 0Ah, then print it",
    "read string dos interrupt 21h service 0a input line",
    r"""
[org 0x100]
jmp start

prompt: db 'Type your name: $'
buffer: db 30                   ; maximum characters
        db 0                    ; characters actually typed
        times 32 db 0           ; the text itself

start:
    mov ah, 0x09
    mov dx, prompt
    int 0x21
    mov ah, 0x0A                 ; DOS: read a line into the buffer
    mov dx, buffer
    int 0x21
    mov ah, 0x09
    mov dx, crlf
    int 0x21
    mov bl, [buffer + 1]         ; BL = how many characters came in
    xor bh, bh
    mov byte [buffer + 2 + bx], '$'   ; terminate it for service 09h
    mov dx, buffer + 2
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21

crlf: db 13, 10, '$'
""")

add("048_dos_print_roll_number", "Roll number printed with DOS services",
    "roll number print dos interrupt 21h string name",
    r"""
[org 0x100]
jmp start

line1: db 'Roll No: 25F0537', 13, 10, '$'
line2: db 'Name   : Asmad Nadeem', 13, 10, '$'
line3: db 'Course : COAL', 13, 10, '$'

start:
    mov ah, 0x09
    mov dx, line1
    int 0x21
    mov ah, 0x09
    mov dx, line2
    int 0x21
    mov ah, 0x09
    mov dx, line3
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("049_dos_print_date", "Today's date read from DOS and printed",
    "date dos interrupt 21h service 2a day month year",
    r"""
[org 0x100]
jmp start

msg:   db 'Date: $'
slash: db '/$'

start:
    mov ah, 0x2A                 ; DOS: get date, CX = year, DH = month, DL = day
    int 0x21
    push dx                      ; keep day and month
    mov ah, 0x09
    mov dx, msg
    int 0x21
    pop dx
    push dx
    mov al, dl                   ; day
    xor ah, ah
    call print_num
    mov ah, 0x09
    mov dx, slash
    int 0x21
    pop dx
    mov al, dh                   ; month
    xor ah, ah
    call print_num
    mov ah, 0x09
    mov dx, slash
    int 0x21
    mov ax, cx                   ; year
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
""")

add("050_dos_print_time", "Current time read from DOS and printed",
    "time dos interrupt 21h service 2c hours minutes seconds",
    r"""
[org 0x100]
jmp start

msg:   db 'Time: $'
colon: db ':$'

start:
    mov ah, 0x2C                 ; CH = hour, CL = minute, DH = second
    int 0x21
    push cx
    push dx
    mov ah, 0x09
    mov dx, msg
    int 0x21
    pop dx
    pop cx
    mov al, ch
    xor ah, ah
    call print_num
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov al, cl
    xor ah, ah
    call print_num
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov al, dh
    xor ah, ah
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
""")


# ------------------------------------------------------- string instructions
add("051_string_length_scasb", "Length of a string found with SCASB",
    "string length scasb repne scan characters",
    r"""
[org 0x100]
jmp start

msg:  db 'ASSEMBLY LANGUAGE', 0
text: db 'Length = $'

start:
    mov ax, ds
    mov es, ax                   ; SCASB compares ES:DI with AL
    mov di, msg
    mov cx, 0xFFFF               ; look at most this many bytes
    xor al, al                   ; we are looking for the 0 terminator
    cld
    repne scasb
    mov ax, 0xFFFF
    sub ax, cx
    dec ax                       ; AX = characters before the 0
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
""")

add("052_string_copy_movsb", "String copied with MOVSB",
    "string copy movsb rep movs destination source",
    r"""
[org 0x100]
jmp start

src:  db 'COPY THIS TEXT', 0
dst:  times 20 db 0

start:
    mov ax, ds
    mov es, ax
    mov si, src                  ; DS:SI source
    mov di, dst                  ; ES:DI destination
    mov cx, 15                   ; characters to copy
    cld
    rep movsb                    ; copy CX bytes
    mov byte [di], '$'           ; make it printable
    mov ah, 0x09
    mov dx, dst
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("053_string_compare_cmpsb", "Two strings compared with CMPSB",
    "string compare cmpsb equal different rep",
    r"""
[org 0x100]
jmp start

one:  db 'HELLO', 0
two:  db 'HELLO', 0
same: db 'The strings are equal$'
diff: db 'The strings are different$'

start:
    mov ax, ds
    mov es, ax
    mov si, one
    mov di, two
    mov cx, 5
    cld
    repe cmpsb                   ; compare until a difference or CX = 0
    jne not_same
    mov dx, same
    jmp print
not_same:
    mov dx, diff
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("054_string_concatenate", "Two strings joined into one buffer",
    "string concatenate join append copy",
    r"""
[org 0x100]
jmp start

first:  db 'ASSEMBLY ', 0
second: db 'LANGUAGE', 0
buffer: times 40 db 0

start:
    mov si, first
    mov di, buffer
copy_first:
    lodsb
    cmp al, 0
    je copy_second
    stosb
    jmp copy_first
copy_second:
    mov si, second
copy_loop:
    lodsb
    stosb                        ; the 0 goes across too
    cmp al, 0
    jne copy_loop
    mov byte [di - 1], '$'
    mov ah, 0x09
    mov dx, buffer
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("055_string_find_char", "Position of a character inside a string",
    "find character position string search index",
    r"""
[org 0x100]
jmp start

msg:   db 'COMPUTER', 0
want:  db 'P'
text:  db 'Position (0 based) = $'
none:  db 'Character not found$'

start:
    mov si, msg
    mov bl, [want]
    xor cx, cx                   ; CX = position
search:
    mov al, [si]
    cmp al, 0
    je not_found
    cmp al, bl
    je found
    inc si
    inc cx
    jmp search
not_found:
    mov ah, 0x09
    mov dx, none
    int 0x21
    jmp done
found:
    push cx
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
done:
    mov ax, 0x4C00
    int 0x21

print_num:
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
""")

add("056_string_count_vowels", "Count the vowels in a sentence",
    "count vowels string loop letters aeiou",
    r"""
[org 0x100]
jmp start

msg:  db 'COMPUTER ARCHITECTURE AND ASSEMBLY LANGUAGE', 0
text: db 'Vowels = $'

start:
    mov si, msg
    xor bl, bl                   ; BL = vowel count
next_char:
    lodsb
    cmp al, 0
    je done
    mov ah, al
    and ah, 0xDF                 ; upper case: clear bit 5
    cmp ah, 'A'
    je vowel
    cmp ah, 'E'
    je vowel
    cmp ah, 'I'
    je vowel
    cmp ah, 'O'
    je vowel
    cmp ah, 'U'
    je vowel
    jmp next_char
vowel:
    inc bl
    jmp next_char
done:
    mov ah, 0x09
    mov dx, text
    int 0x21
    xor bh, bh
    mov ax, bx
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
""")

add("057_string_to_upper", "Whole string converted to capital letters",
    "uppercase convert string lower to upper ascii",
    r"""
[org 0x100]
jmp start

msg: db 'assembly language', 0

start:
    mov si, msg
next_char:
    mov al, [si]
    cmp al, 0
    je done
    cmp al, 'a'
    jb skip
    cmp al, 'z'
    ja skip
    sub byte [si], 32            ; a..z becomes A..Z
skip:
    inc si
    jmp next_char
done:
    mov byte [si], '$'
    mov ah, 0x09
    mov dx, msg
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("058_string_to_lower", "Whole string converted to small letters",
    "lowercase convert string upper to lower ascii",
    r"""
[org 0x100]
jmp start

msg: db 'ASSEMBLY LANGUAGE', 0

start:
    mov si, msg
next_char:
    mov al, [si]
    cmp al, 0
    je done
    cmp al, 'A'
    jb skip
    cmp al, 'Z'
    ja skip
    add byte [si], 32            ; A..Z becomes a..z
skip:
    inc si
    jmp next_char
done:
    mov byte [si], '$'
    mov ah, 0x09
    mov dx, msg
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("059_string_palindrome", "Check whether a word reads the same backwards",
    "palindrome string reverse compare check",
    r"""
[org 0x100]
jmp start

text: db 'MADAM', 0
yes:  db 'It is a palindrome$'
no:   db 'It is not a palindrome$' 

start:
    mov si, text
    xor cx, cx
find_end:
    cmp byte [si], 0
    je have_end
    inc si
    inc cx
    jmp find_end
have_end:
    dec si                       ; SI = last character
    mov di, text                 ; DI = first character
check:
    cmp di, si
    jae equal
    mov al, [di]
    cmp al, [si]
    jne different
    inc di
    dec si
    jmp check
equal:
    mov dx, yes
    jmp print
different:
    mov dx, no
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("060_string_replace_char", "Every 'A' in the string replaced by 'X'",
    "replace character string change letter",
    r"""
[org 0x100]
jmp start

msg: db 'CANADA AUSTRALIA', 0

start:
    mov si, msg
next_char:
    mov al, [si]
    cmp al, 0
    je done
    cmp al, 'A'
    jne skip
    mov byte [si], 'X'
skip:
    inc si
    jmp next_char
done:
    mov byte [si], '$'
    mov ah, 0x09
    mov dx, msg
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("061_string_count_words", "Count the words in a sentence",
    "count words string spaces sentence",
    r"""
[org 0x100]
jmp start

msg:  db 'COMPUTER ARCHITECTURE AND ASSEMBLY LANGUAGE', 0
text: db 'Words = $'

start:
    mov si, msg
    xor bl, bl                   ; word count
    mov al, [si]
    cmp al, 0
    je done
    inc bl                       ; the sentence starts with a word
next_char:
    lodsb
    cmp al, 0
    je done
    cmp al, ' '
    jne next_char
    inc bl                       ; a space starts the next word
    jmp next_char
done:
    mov ah, 0x09
    mov dx, text
    int 0x21
    xor bh, bh
    mov ax, bx
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
""")

add("062_string_copy_words", "Array of words copied with MOVSW",
    "copy words movsw array word block",
    r"""
[org 0x100]
jmp start

src: dw 10, 20, 30, 40, 50
dst: dw 0, 0, 0, 0, 0

start:
    mov ax, ds
    mov es, ax
    mov si, src
    mov di, dst
    mov cx, 5                    ; five words
    cld
    rep movsw                    ; copy CX words (2 bytes each)
    mov ax, [dst + 8]            ; the last word that arrived
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
""")

add("063_string_reverse_in_place", "String reversed inside its own buffer",
    "reverse string in place swap two pointers",
    r"""
[org 0x100]
jmp start

msg: db 'REVERSE ME', 0

start:
    mov si, msg
    xor cx, cx
find_end:
    cmp byte [si], 0
    je have_end
    inc si
    inc cx
    jmp find_end
have_end:
    dec si
    mov di, msg
reverse:
    cmp di, si
    jae done
    mov al, [di]
    mov bl, [si]
    mov [di], bl
    mov [si], al
    inc di
    dec si
    jmp reverse
done:
    mov di, msg
    xor cx, cx
add_end:
    cmp byte [di], 0
    je print
    inc di
    jmp add_end
print:
    mov byte [di], '$'
    mov ah, 0x09
    mov dx, msg
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("064_string_char_frequency", "How many times a letter appears in a string",
    "frequency character count string occurrences",
    r"""
[org 0x100]
jmp start

msg:  db 'ASSEMBLY ASSIGNMENT', 0
want: db 'S'
text: db 'Count = $'

start:
    mov si, msg
    mov dl, [want]
    xor bl, bl
next_char:
    lodsb
    cmp al, 0
    je done
    cmp al, dl
    jne next_char
    inc bl
    jmp next_char
done:
    mov ah, 0x09
    mov dx, text
    int 0x21
    xor bh, bh
    mov ax, bx
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
""")

add("065_string_length_manual", "String length counted without string instructions",
    "string length manual loop count characters",
    r"""
[org 0x100]
jmp start

msg:  db 'COUNT MY CHARACTERS', 0
text: db 'Length = $'

start:
    mov si, msg
    xor cx, cx
next_char:
    cmp byte [si], 0
    je done
    inc si
    inc cx
    jmp next_char
done:
    push cx
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
""")

add("066_string_compare_ignore_case", "Compare two strings ignoring case",
    "compare strings ignore case uppercase cmpsb",
    r"""
[org 0x100]
jmp start

one:  db 'Assembly', 0
two:  db 'ASSEMBLY', 0
same: db 'Same word (case ignored)$'
diff: db 'Different words$'

start:
    mov si, one
    mov di, two
compare:
    mov al, [si]
    mov bl, [di]
    and al, 0xDF                 ; both to upper case
    and bl, 0xDF
    cmp al, bl
    jne different
    cmp al, 0
    je equal
    inc si
    inc di
    jmp compare
equal:
    mov dx, same
    jmp print
different:
    mov dx, diff
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")


# ------------------------------------------------------ numbers and arrays
add("067_numbers_add", "Two numbers added and the sum printed",
    "add two numbers sum arithmetic print number",
    r"""
[org 0x100]
jmp start

a:    dw 1234
b:    dw 4321
text: db 'Sum = $'

start:
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [a]
    add ax, [b]
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("068_numbers_multiply", "Multiplication done by shift and add",
    "multiply shift add product without mul times",
    r"""
[org 0x100]
jmp start

a:    dw 12
b:    dw 11
text: db 'Product = $'

start:
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [a]
    mov bx, [b]
    xor dx, dx                   ; DX = running total
multiply:
    test bx, 1                   ; lowest bit set?
    jz skip_add
    add dx, ax
skip_add:
    shl ax, 1                    ; AX = AX * 2
    shr bx, 1                    ; move to the next bit of BX
    jnz multiply
    mov ax, dx
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("069_numbers_divide", "Division with quotient and remainder printed",
    "divide division quotient remainder div",
    r"""
[org 0x100]
jmp start

a:      dw 47
b:      dw 5
qtext:  db 'Quotient  = $'
rtext:  db 13, 10, 'Remainder = $'

start:
    mov ax, [a]
    xor dx, dx
    div word [b]                 ; AX = quotient, DX = remainder
    push dx
    push ax
    mov ah, 0x09
    mov dx, qtext
    int 0x21
    pop ax
    call print_num
    mov ah, 0x09
    mov dx, rtext
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("070_numbers_factorial", "Factorial of a number with a loop",
    "factorial loop multiply number",
    r"""
[org 0x100]
jmp start

n:    dw 6
text: db 'Factorial = $'

start:
    mov cx, [n]                  ; CX counts down from n
    mov ax, 1                    ; AX = running product
multiply:
    mul cx                       ; DX:AX = AX * CX
    loop multiply
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("071_numbers_fibonacci", "First ten Fibonacci numbers",
    "fibonacci series sequence loop numbers",
    r"""
[org 0x100]
jmp start

start:
    mov ax, 0                    ; first number
    mov bx, 1                    ; second number
    mov cx, 10                   ; how many to print
next:
    push ax
    push bx
    push cx
    call print_num
    mov ah, 0x02
    mov dl, ' '
    int 0x21
    pop cx
    pop bx
    pop ax
    mov dx, ax
    add dx, bx                   ; next = previous two added
    mov ax, bx
    mov bx, dx
    loop next
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("072_numbers_prime", "Check whether a number is prime",
    "prime number check divisor loop",
    r"""
[org 0x100]
jmp start

n:    dw 97
yes:  db 'Prime$'
no:   db 'Not prime$'

start:
    mov ax, [n]
    cmp ax, 2
    jb not_prime
    mov cx, 2                    ; try every divisor from 2
    mov bx, ax
    shr bx, 1                    ; up to n / 2
check:
    cmp cx, bx
    ja is_prime
    mov ax, [n]
    xor dx, dx
    div cx
    test dx, dx
    jz not_prime
    inc cx
    jmp check
is_prime:
    mov dx, yes
    jmp print
not_prime:
    mov dx, no
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("073_array_sum", "Sum of all the numbers in an array",
    "array sum total elements loop",
    r"""
[org 0x100]
jmp start

data: dw 10, 25, 7, 88, 42, 3
count: dw 6
text: db 'Sum = $'

start:
    mov si, data
    mov cx, [count]
    xor ax, ax
add_loop:
    add ax, [si]
    add si, 2
    loop add_loop
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("074_array_max", "Largest number in an array",
    "array maximum largest max element",
    r"""
[org 0x100]
jmp start

data: dw 10, 25, 7, 88, 42, 3
count: dw 6
text: db 'Maximum = $'

start:
    mov si, data
    mov cx, [count]
    dec cx
    mov ax, [si]                 ; AX = best so far
    add si, 2
compare:
    cmp ax, [si]
    jae keep
    mov ax, [si]
keep:
    add si, 2
    loop compare
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("075_array_min", "Smallest number in an array",
    "array minimum smallest min element",
    r"""
[org 0x100]
jmp start

data: dw 10, 25, 7, 88, 42, 3
count: dw 6
text: db 'Minimum = $'

start:
    mov si, data
    mov cx, [count]
    dec cx
    mov ax, [si]
    add si, 2
compare:
    cmp ax, [si]
    jbe keep
    mov ax, [si]
keep:
    add si, 2
    loop compare
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("076_array_average", "Average of an array, integer division",
    "array average mean sum divide",
    r"""
[org 0x100]
jmp start

data:  dw 10, 20, 30, 40, 50
count: dw 5
text:  db 'Average = $'

start:
    mov si, data
    mov cx, [count]
    xor ax, ax
add_loop:
    add ax, [si]
    add si, 2
    loop add_loop
    xor dx, dx
    div word [count]             ; AX = total / count
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("077_sort_bubble", "Bubble sort of a word array, then print it",
    "bubble sort array ascending swap nested loops",
    r"""
[org 0x100]
jmp start

data:  dw 88, 42, 7, 25, 10, 3
count: dw 6

start:
    mov cx, [count]
    dec cx                       ; number of passes
outer:
    push cx
    mov si, data
    mov bx, cx                   ; comparisons this pass
inner:
    mov ax, [si]
    cmp ax, [si + 2]
    jbe no_swap
    xchg ax, [si + 2]            ; swap the pair
    mov [si], ax
no_swap:
    add si, 2
    dec bx
    jnz inner
    pop cx
    loop outer
    mov si, data
    mov cx, [count]
print_loop:
    mov ax, [si]
    push cx
    push si
    call print_num
    mov ah, 0x02
    mov dl, ' '
    int 0x21
    pop si
    pop cx
    add si, 2
    loop print_loop
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("078_sort_selection", "Selection sort of a word array",
    "selection sort array minimum swap sort",
    r"""
[org 0x100]
jmp start

data:  dw 64, 25, 12, 22, 11
count: dw 5

start:
    xor si, si                   ; SI = i, the slot being filled
outer:
    mov ax, [count]
    dec ax                       ; last slot needs no pass
    cmp si, ax
    jae print_all
    mov di, si                   ; DI = index of the smallest seen
    mov dx, si
    inc dx                       ; DX = j, the scanning index
scan:
    cmp dx, [count]
    jae swap_step
    push si
    mov si, dx                   ; AX = data[j]
    shl si, 1
    mov ax, [data + si]
    mov si, di                   ; BX = data[smallest]
    shl si, 1
    mov bx, [data + si]
    pop si
    cmp ax, bx
    jae next_j
    mov di, dx                   ; a smaller value was found
next_j:
    inc dx
    jmp scan
swap_step:
    cmp di, si
    je next_i                    ; already in place
    mov bx, si
    shl bx, 1
    mov ax, [data + bx]          ; AX = data[i]
    push ax
    mov bx, di
    shl bx, 1
    mov ax, [data + bx]          ; AX = data[smallest]
    mov bx, si
    shl bx, 1
    mov [data + bx], ax
    pop ax
    mov bx, di
    shl bx, 1
    mov [data + bx], ax
next_i:
    inc si
    jmp outer
print_all:
    mov si, data
    mov cx, [count]
print_loop:
    mov ax, [si]
    push cx
    push si
    call print_num
    mov ah, 0x02
    mov dl, ' '
    int 0x21
    pop si
    pop cx
    add si, 2
    loop print_loop
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("079_search_linear", "Linear search for a number in an array",
    "linear search find number array sequential",
    r"""
[org 0x100]
jmp start

data:  dw 10, 25, 7, 88, 42, 3
count: dw 6
want:  dw 88
found: db 'Found at index $'
lost:  db 'Not found$'

start:
    mov si, data
    mov cx, [count]
    xor bx, bx                   ; BX = index
next:
    mov ax, [si]
    cmp ax, [want]
    je hit
    add si, 2
    inc bx
    loop next
    mov ah, 0x09
    mov dx, lost
    int 0x21
    jmp done
hit:
    push bx
    mov ah, 0x09
    mov dx, found
    int 0x21
    pop ax
    call print_num
done:
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("080_search_binary", "Binary search in a sorted array",
    "binary search sorted array middle divide",
    r"""
[org 0x100]
jmp start

data:  dw 3, 7, 10, 25, 42, 88
count: dw 6
want:  dw 42
found: db 'Found at index $'
lost:  db 'Not found$'

start:
    mov ax, 0                    ; AX = low
    mov bx, [count]
    dec bx                       ; BX = high
scan:
    cmp ax, bx
    jg missing
    mov dx, ax
    add dx, bx
    shr dx, 1                    ; DX = middle index
    push ax
    mov si, dx
    shl si, 1
    mov cx, [data + si]
    pop ax
    cmp cx, [want]
    je hit
    jl go_right
    mov bx, dx
    dec bx
    jmp scan
go_right:
    mov ax, dx
    inc ax
    jmp scan
missing:
    mov ah, 0x09
    mov dx, lost
    int 0x21
    jmp done
hit:
    push dx
    mov ah, 0x09
    mov dx, found
    int 0x21
    pop ax
    call print_num
done:
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("081_array_even_odd", "Count even and odd numbers in an array",
    "count even odd numbers array test bit",
    r"""
[org 0x100]
jmp start

data:  dw 10, 25, 7, 88, 42, 3
count: dw 6
etext: db 'Even = $'
otext: db ' Odd = $'

start:
    mov si, data
    mov cx, [count]
    xor bl, bl                   ; BL = even count
    xor bh, bh                   ; BH = odd count
next:
    mov ax, [si]
    test ax, 1                   ; lowest bit = odd
    jz is_even
    inc bh
    jmp step
is_even:
    inc bl
step:
    add si, 2
    loop next
    mov ah, 0x09
    mov dx, etext
    int 0x21
    xor ah, ah
    mov al, bl
    call print_num
    mov ah, 0x09
    mov dx, otext
    int 0x21
    xor ah, ah
    mov al, bh
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("082_numbers_reverse_digits", "Digits of a number printed in reverse",
    "reverse digits number divide remainder",
    r"""
[org 0x100]
jmp start

n:    dw 12345
text: db 'Reversed = $'

start:
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [n]
    mov bx, 10
reverse:
    xor dx, dx
    div bx                       ; DX = last digit
    push ax
    mov ah, 0x02
    add dl, '0'
    int 0x21
    pop ax
    test ax, ax
    jnz reverse
    mov ax, 0x4C00
    int 0x21
""")


# ------------------------------------- stack, subroutines, interrupts, hooks
add("083_stack_push_pop", "Stack used to reverse three pushes",
    "stack push pop lifo demonstration order",
    r"""
[org 0x100]
jmp start

one: db '1$'
two: db '2$'
three: db '3$'

start:
    push word [slot1]
    push word [slot2]
    push word [slot3]
    pop ax                       ; last in, first out
    mov dx, one
    call show_pair
    pop ax
    mov dx, two
    call show_pair
    pop ax
    mov dx, three
    call show_pair
    mov ax, 0x4C00
    int 0x21

show_pair:                       ; DX = message, AX = value
    push ax
    mov ah, 0x09
    int 0x21
    pop ax
    call print_num
    mov ah, 0x02
    mov dl, ' '
    int 0x21
    ret
""" + PRINT + r"""
slot1: dw 11
slot2: dw 22
slot3: dw 33
""")

add("084_stack_reverse_array", "Array reversed by pushing it through the stack",
    "stack reverse array push pop words",
    r"""
[org 0x100]
jmp start

data:  dw 1, 2, 3, 4, 5
count: dw 5

start:
    mov si, data
    mov cx, [count]
push_loop:
    push word [si]
    add si, 2
    loop push_loop
    mov si, data
    mov cx, [count]
pop_loop:
    pop ax
    mov [si], ax
    add si, 2
    loop pop_loop
    mov si, data
    mov cx, [count]
print_loop:
    mov ax, [si]
    push cx
    push si
    call print_num
    mov ah, 0x02
    mov dl, ' '
    int 0x21
    pop si
    pop cx
    add si, 2
    loop print_loop
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("085_subroutine_max", "Subroutine that returns the larger of two numbers",
    "subroutine procedure max two numbers call ret",
    r"""
[org 0x100]
jmp start

a:    dw 42
b:    dw 88
text: db 'Larger = $'

start:
    mov ax, [a]
    mov bx, [b]
    call max_of_two               ; result comes back in AX
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

max_of_two:                      ; AX, BX in, AX = larger
    cmp ax, bx
    jae bigger
    mov ax, bx
bigger:
    ret
""" + PRINT)

add("086_subroutine_print_array", "Subroutine that prints a whole array",
    "subroutine print array loop procedure parameters",
    r"""
[org 0x100]
jmp start

data:  dw 10, 20, 30, 40, 50
count: dw 5

start:
    mov si, data                 ; SI = address
    mov cx, [count]              ; CX = how many
    call print_array
    mov ax, 0x4C00
    int 0x21

print_array:                     ; SI, CX in, nothing out
    push ax
    push bx
    push cx
    push si
next:
    mov ax, [si]
    call print_num
    mov ah, 0x02
    mov dl, ' '
    int 0x21
    add si, 2
    loop next
    pop si
    pop cx
    pop bx
    pop ax
    ret
""" + PRINT)

add("087_recursive_factorial", "Factorial computed by a recursive subroutine",
    "recursive factorial subroutine call stack recursion",
    r"""
[org 0x100]
jmp start

n:    dw 6
text: db 'Factorial = $'

start:
    mov ax, [n]
    call factorial                ; AX = n!
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

factorial:                       ; AX in, AX = AX!
    cmp ax, 1
    jbe base
    push ax                       ; save n
    dec ax
    call factorial                ; AX = (n-1)!
    pop bx                        ; BX = n
    mul bx                        ; AX = n * (n-1)!
    ret
base:
    mov ax, 1
    ret
""" + PRINT)

add("088_recursive_fibonacci", "Fibonacci number computed recursively",
    "recursive fibonacci subroutine recursion two calls",
    r"""
[org 0x100]
jmp start

n:    dw 10
text: db 'Fibonacci = $'

start:
    mov ax, [n]
    call fib                      ; AX = fib(n)
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

fib:                             ; AX = n, returns AX = fib(n)
    cmp ax, 2
    jb fib_base
    push ax
    dec ax
    call fib                      ; AX = fib(n-1)
    mov bx, ax
    pop ax
    push bx
    sub ax, 2
    call fib                      ; AX = fib(n-2)
    pop bx
    add ax, bx
    ret
fib_base:
    ret
""" + PRINT)

add("089_subroutine_registers", "Parameters passed to a subroutine in registers",
    "parameters registers subroutine add two numbers convention",
    r"""
[org 0x100]
jmp start

a:    dw 30
b:    dw 12
text: db 'Difference = $'

start:
    mov ax, [a]
    mov bx, [b]
    call subtract                 ; AX = AX - BX
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

subtract:                        ; AX - BX, result in AX
    sub ax, bx
    ret
""" + PRINT)

add("090_subroutine_stack_params", "Parameters passed to a subroutine on the stack",
    "parameters stack subroutine push bp calling convention",
    r"""
[org 0x100]
jmp start

text: db 'Total = $'

start:
    mov ax, 100
    push ax                       ; first parameter
    mov ax, 250
    push ax                       ; second parameter
    call add_two                  ; reads both from the stack
    add sp, 4                     ; caller removes the parameters
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

add_two:                         ; [bp+4] and [bp+6] are the parameters
    push bp
    mov bp, sp
    mov ax, [bp + 4]
    add ax, [bp + 6]
    pop bp
    ret
""" + PRINT)

add("091_subroutine_local_vars", "Subroutine with its own local variables on the stack",
    "local variables bp stack frame subroutine",
    r"""
[org 0x100]
jmp start

text: db 'Square = $'

start:
    mov ax, 12
    push ax
    call square
    add sp, 2
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

square:                          ; one local word, [bp-2]
    push bp
    mov bp, sp
    sub sp, 2                     ; make room for the local
    mov ax, [bp + 4]
    mov [bp - 2], ax              ; local = parameter
    mul word [bp - 2]             ; DX:AX = local * local
    mov sp, bp                    ; throw the local away
    pop bp
    ret
""" + PRINT)

add("092_stack_balanced_parentheses", "Brackets checked with a stack",
    "balanced parentheses brackets stack check string",
    r"""
[org 0x100]
jmp start

msg:  db '((A+B)*(C-D))', 0
ok:   db 'Balanced$'
bad:  db 'Not balanced$'
depth: dw 0

start:
    mov si, msg
next_char:
    lodsb
    cmp al, 0
    je check_end
    cmp al, '('
    jne maybe_close
    inc word [depth]              ; push
    jmp next_char
maybe_close:
    cmp al, ')'
    jne next_char
    cmp word [depth], 0
    je fail
    dec word [depth]              ; pop
    jmp next_char
check_end:
    cmp word [depth], 0
    jne fail
    mov dx, ok
    jmp print
fail:
    mov dx, bad
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("093_hook_keyboard_isr", "Own interrupt handler hooked on INT 9, then restored",
    "hook interrupt keyboard isr int 9 handler restore ivt",
    r"""
[org 0x100]
jmp start

oldtimer: dd 0
count:    db 0
text:     db 'Key presses counted, press a key$'

myisr:                           ; our own keyboard handler
    inc byte [cs:count]
    jmp far [cs:oldtimer]        ; pass the key to the old handler

start:
    mov ah, 0x09
    mov dx, text
    int 0x21
    cli                          ; interrupts off while we change the IVT
    xor ax, ax
    mov es, ax
    mov ax, [es:9*4]             ; save the old INT 9 vector
    mov bx, [es:9*4+2]
    mov [oldtimer], ax
    mov [oldtimer+2], bx
    mov word [es:9*4], myisr     ; install ours
    mov [es:9*4+2], cs
    sti
    mov ah, 0x00                 ; wait for one key
    int 0x16
    cli
    mov ax, [oldtimer]           ; put the old handler back
    mov [es:9*4], ax
    mov bx, [oldtimer+2]
    mov [es:9*4+2], bx
    sti
    mov ax, 0x4C00
    int 0x21
""")

add("094_timer_interrupt_1c", "Timer tick handler hooked on INT 1Ch",
    "timer interrupt 1ch tick count handler hook bios",
    r"""
[org 0x100]
jmp start

oldtimer: dd 0
ticks:    db 0
msg:      db 'Waiting about one second...', 13, 10, '$'

mytimer:                         ; runs on every timer tick (18.2 per second)
    inc byte [cs:ticks]
    jmp far [cs:oldtimer]

start:
    mov ah, 0x09
    mov dx, msg
    int 0x21
    cli
    xor ax, ax
    mov es, ax
    mov ax, [es:0x1C*4]
    mov bx, [es:0x1C*4+2]
    mov [oldtimer], ax
    mov [oldtimer+2], bx
    mov word [es:0x1C*4], mytimer
    mov [es:0x1C*4+2], cs
    sti
tick_wait:
    cmp byte [ticks], 18         ; about one second
    jb tick_wait
    cli
    mov ax, [oldtimer]
    mov [es:0x1C*4], ax
    mov bx, [oldtimer+2]
    mov [es:0x1C*4+2], bx
    sti
    mov ax, 0x4C00
    int 0x21
""")

add("095_custom_interrupt_80h", "Own interrupt INT 80h installed and called",
    "custom interrupt 80h install call handler iret",
    r"""
[org 0x100]
jmp start

old80: dd 0
msg:   db 'INT 80h handler was called$'

my80:                            ; our handler: prints and returns
    push ax
    push dx
    mov ah, 0x09
    mov dx, msg
    int 0x21
    pop dx
    pop ax
    iret

start:
    cli
    xor ax, ax
    mov es, ax
    mov ax, [es:0x80*4]
    mov bx, [es:0x80*4+2]
    mov [old80], ax
    mov [old80+2], bx
    mov word [es:0x80*4], my80
    mov [es:0x80*4+2], cs
    sti
    int 0x80                     ; call it
    cli
    mov ax, [old80]              ; restore the old vector
    mov [es:0x80*4], ax
    mov bx, [old80+2]
    mov [es:0x80*4+2], bx
    sti
    mov ax, 0x4C00
    int 0x21
""")

add("096_ivt_read", "Address of the INT 21h handler read from the IVT",
    "interrupt vector table ivt read address int 21h segment offset",
    r"""
[org 0x100]
jmp start

text: db 'INT 21h vector: $'
dash: db ': $'

start:
    xor ax, ax
    mov es, ax                   ; ES = 0000, the interrupt vector table
    mov ax, [es:0x21*4]          ; offset of the INT 21h handler
    mov bx, [es:0x21*4+2]        ; segment of the handler
    push bx
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ah, 0x09
    mov dx, dash
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21

print_hex:                       ; AX printed as four hex digits
    push ax
    push bx
    push cx
    push dx
    mov bx, ax
    mov cx, 4
next_digit:
    rol bx, 4
    mov dl, bl
    and dl, 0x0F
    add dl, '0'
    cmp dl, '9'
    jbe show
    add dl, 7                    ; A..F
show:
    mov ah, 0x02
    int 0x21
    loop next_digit
    pop dx
    pop cx
    pop bx
    pop ax
    ret
""")

add("097_int3_breakpoint", "INT 3 breakpoint and a software interrupt chain",
    "int 3 breakpoint software interrupt debug trap",
    r"""
[org 0x100]
jmp start

msg: db 'Before the breakpoint', 13, 10, '$'
after: db 'After the breakpoint', 13, 10, '$'

start:
    mov ah, 0x09
    mov dx, msg
    int 0x21
    int 3                        ; breakpoint: debugger stops here
    mov ah, 0x09
    mov dx, after
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("098_hardware_keyboard_flags", "Keyboard shift flags read from the BIOS data area",
    "hardware keyboard flags bios data area 0040 shift ctrl alt",
    r"""
[org 0x100]
jmp start

text: db 'Keyboard flag byte: $'

start:
    mov ax, 0x0040
    mov es, ax                   ; BIOS data area starts at 0040:0000
    mov al, [es:0x17]            ; keyboard flag byte
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    xor ah, ah
    call print_hex
    mov ax, 0x4C00
    int 0x21

print_hex:
    push ax
    push bx
    push cx
    push dx
    mov bx, ax
    mov cx, 2
next_digit:
    rol bl, 4
    mov dl, bl
    and dl, 0x0F
    add dl, '0'
    cmp dl, '9'
    jbe show
    add dl, 7
show:
    mov ah, 0x02
    int 0x21
    loop next_digit
    pop dx
    pop cx
    pop bx
    pop ax
    ret
""")

add("099_interrupt_chain_21h", "Old INT 21h handler saved, counted and chained",
    "chain interrupts old handler save restore call ivt 21h count",
    r"""
[org 0x100]
jmp start

old21: dd 0
calls: db 0
msg:   db 'DOS calls counted so far: $'

my21:                            ; runs before the real DOS handler
    inc byte [cs:calls]
    jmp far [cs:old21]           ; chain to the old handler

start:
    cli
    xor ax, ax
    mov es, ax
    mov ax, [es:0x21*4]
    mov bx, [es:0x21*4+2]
    mov [old21], ax
    mov [old21+2], bx
    mov word [es:0x21*4], my21
    mov [es:0x21*4+2], cs
    sti
    mov ah, 0x09
    mov dx, msg
    int 0x21
    mov ah, 0x09
    mov dx, msg
    int 0x21
    cli
    mov ax, [old21]
    mov [es:0x21*4], ax
    mov bx, [old21+2]
    mov [es:0x21*4+2], bx
    sti
    xor ah, ah
    mov al, [calls]
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("100_final_banner", "Clear screen, print a banner, wait for a key",
    "final banner clear screen print name wait key complete program",
    r"""
[org 0x100]
jmp start

banner: db '*** ASSEMBLY LANGUAGE TEMPLATE ***', 13, 10
        db 'Press any key to finish', 13, 10, '$'

start:
    mov ax, 0x0003               ; text mode, clears the screen
    int 0x10
    mov ah, 0x09
    mov dx, banner
    int 0x21
    mov ah, 0x00                 ; wait for one key
    int 0x16
    mov ax, 0x4C00
    int 0x21
""")


HEX = r"""
print_hex:                       ; AX printed as four hex digits
    push ax
    push bx
    push cx
    push dx
    mov bx, ax
    mov cx, 4
hex_digit:
    rol bx, 4
    mov dl, bl
    and dl, 0x0F
    add dl, '0'
    cmp dl, '9'
    jbe hex_show
    add dl, 7
hex_show:
    mov ah, 0x02
    int 0x21
    loop hex_digit
    pop dx
    pop cx
    pop bx
    pop ax
    ret
"""


# ---------------------------------------------------- bit manipulation
add("101_bit_swap_pairs", "Swap every pair of bits in AX",
    "swap every pair of bits bit pairs ax nibble",
    r"""
[org 0x100]
jmp start

value: dw 0xB4                  ; 1011 0100
text:  db 'Swapped = $'

start:
    mov ax, [value]
    mov bx, ax
    and bx, 0xAA                ; the odd bits of every pair
    shr bx, 1                   ; move them down
    and ax, 0x55                ; the even bits of every pair
    shl ax, 1                   ; move them up
    or ax, bx                   ; put the pairs back together
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("102_bit_trace_flags", "Carry, ADC, CMC, XOR, SHR and RCR in one sequence",
    "trace carry flag adc cmc xor shr rcr sequence",
    r"""
[org 0x100]
jmp start

text: db 'AX after the sequence = $'

start:
    stc                         ; carry = 1
    mov ax, 0x0537              ; roll number 25F0537
    adc ah, 0x41                ; first letter of the name, plus carry
    cmc                         ; complement the carry
    xor ah, al
    mov cl, 4
    shr al, cl
    rcr ah, cl                  ; rotate through carry
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("103_bit_swap_nibbles", "Swap the nibbles inside each byte of AX",
    "swap the nibbles in each byte ax rotate",
    r"""
[org 0x100]
jmp start

text: db 'AX = $'

start:
    mov ax, 0x1234
    rol ah, 4                   ; 12 -> 21
    rol al, 4                   ; 34 -> 43
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("104_bit_count_complement", "Count the one bits in BX, complement that many low bits of AX",
    "count one bits complement equal number least significant xor",
    r"""
[org 0x100]
jmp start

pattern: dw 0x00F0              ; four ones
value: dw 0x00FF
ctext: db 'Ones = $'
vtext: db '  AX = $'

start:
    mov bx, [pattern]
    mov ax, [value]
    xor cx, cx                  ; CX counts the ones
count_ones:
    test bx, bx
    jz counted
    shr bx, 1
    adc cx, 0
    jmp count_ones
counted:
    mov dx, 1                   ; DX = 1 shifted left by the count
    shl dx, cl
    dec dx                      ; DX = mask of that many low bits
    xor ax, dx                  ; complement exactly those bits
    push ax
    push cx
    mov ah, 0x09
    mov dx, ctext
    int 0x21
    pop ax
    call print_num
    mov ah, 0x09
    mov dx, vtext
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + PRINT + HEX)

add("105_bit_multiply_32x32", "Two 32-bit numbers multiplied into a 64-bit answer",
    "multiply two 32bit numbers 64bit answer mul extended",
    r"""
[org 0x100]
jmp start

a_lo: dw 0x1234
a_hi: dw 0x0000
b_lo: dw 0x5678
b_hi: dw 0x0000
r0:   dw 0
r1:   dw 0
r2:   dw 0
r3:   dw 0
text: db 'Product = $'
colon: db ':$'

start:
    mov ax, [a_lo]              ; a_lo * b_lo
    mul word [b_lo]
    mov [r0], ax
    mov [r1], dx

    mov ax, [a_lo]              ; a_lo * b_hi
    mul word [b_hi]
    add [r1], ax
    adc dx, 0
    mov [r2], dx
    mov word [r3], 0

    mov ax, [a_hi]              ; a_hi * b_lo
    mul word [b_lo]
    add [r1], ax
    adc [r2], dx
    adc word [r3], 0

    mov ax, [a_hi]              ; a_hi * b_hi
    mul word [b_hi]
    add [r2], ax
    adc [r3], dx

    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [r3]                ; the 64-bit answer, highest word first
    call print_hex
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov ax, [r2]
    call print_hex
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov ax, [r1]
    call print_hex
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov ax, [r0]
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("106_bit_extract_byte", "Byte copied out of a buffer starting at any bit number",
    "copy byte starting bit number buffer split across two bytes",
    r"""
[org 0x100]
jmp start

buffer: db 0x11, 0x22, 0x33, 0x44, 0x55, 0x66, 0x77, 0x88
bitnum: dw 13                    ; bit 13 of the buffer
text:   db 'Byte = $'

start:
    mov ax, [bitnum]
    mov bl, 8
    div bl                       ; AL = byte number, AH = bit inside it
    xor bh, bh
    mov bl, al
    mov cl, ah                   ; CL = how far to shift
    mov si, buffer
    add si, bx                   ; the bits may straddle two bytes
    mov ax, [si]                 ; read the pair
    shr ax, cl                   ; bring the wanted bit down to bit 0
    and ax, 0x00FF               ; keep exactly one byte
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("107_bit_complement_one", "Complement the bit of BX whose number is in AX",
    "complement corresponding bit ax 0 to 15 xor mask",
    r"""
[org 0x100]
jmp start

which: dw 6
value: dw 0x0000
text:  db 'BX = $'

start:
    mov bx, [value]
    mov ax, [which]
    mov cl, al                   ; shift count
    mov dx, 1
    shl dx, cl                   ; DX = mask for that bit
    xor bx, dx                   ; complement it
    push bx
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("108_bit_ones_until_one", "Count ones again and again until AX becomes one",
    "count ones until ax is one iterations bx",
    r"""
[org 0x100]
jmp start

value: dw 0xC5A3
itext: db 'Iterations = $'
atext: db '  AX = $'

start:
    mov ax, [value]
    xor bx, bx                   ; BX counts the iterations
iterate:
    xor cx, cx                   ; CX counts the ones
    mov dx, ax
count_ones:
    test dx, dx
    jz counted
    shr dx, 1
    adc cx, 0
    jmp count_ones
counted:
    inc bx
    mov ax, cx                   ; the answer becomes the next input
    cmp ax, 1
    ja iterate
    push ax
    mov ah, 0x09
    mov dx, itext
    int 0x21
    mov ax, bx
    call print_num
    mov ah, 0x09
    mov dx, atext
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("109_bit_and_or_xor_not", "AND, OR, XOR and NOT on the same pair of numbers",
    "and or xor not bitwise logical operations truth table bit manipulation masking",
    r"""
[org 0x100]
jmp start

a:     dw 0x0F
b:     dw 0x33
atext: db 'AND OR XOR NOT = $'
gap:   db ' $'

start:
    mov ah, 0x09
    mov dx, atext
    int 0x21

    mov ax, [a]
    and ax, [b]
    call print_hex
    mov ah, 0x09
    mov dx, gap
    int 0x21

    mov ax, [a]
    or ax, [b]
    call print_hex
    mov ah, 0x09
    mov dx, gap
    int 0x21

    mov ax, [a]
    xor ax, [b]
    call print_hex
    mov ah, 0x09
    mov dx, gap
    int 0x21

    mov ax, [a]
    not ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("110_bit_test_positions", "TEST every bit of a byte and print it as bits",
    "test bit positions and check jz bit string",
    r"""
[org 0x100]
jmp start

value: dw 0x00A5
mask:  dw 0x0080
text:  db 'Bits = $'

start:
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov cx, 8
next_bit:
    mov ax, [value]
    test ax, [mask]              ; does not change AX or the mask
    jz is_zero
    mov dl, '1'
    jmp show_bit
is_zero:
    mov dl, '0'
show_bit:
    mov ah, 0x02
    int 0x21
    shr word [mask], 1
    loop next_bit
    mov ax, 0x4C00
    int 0x21
""")

add("111_bit_count_shift", "Number of one bits counted with SHR and ADC",
    "count one bits shr adc loop",
    r"""
[org 0x100]
jmp start

value: dw 0x00B7
text:  db 'Ones = $'

start:
    mov ax, [value]
    xor cx, cx
    mov dx, 16
count:
    shr ax, 1
    adc cx, 0
    dec dx
    jnz count
    push cx
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("112_bit_count_rotate", "Number of one bits counted through the carry flag",
    "count one bits rotate through carry rcl jnc",
    r"""
[org 0x100]
jmp start

value: dw 0x00B7
text:  db 'Ones = $'

start:
    mov ax, [value]
    xor cx, cx
    mov dx, 16
count:
    rcl ax, 1                   ; the top bit drops into the carry
    jnc no_bit
    inc cx
no_bit:
    dec dx
    jnz count
    push cx
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("113_bit_reverse_byte", "The bits of a byte in reverse order",
    "reverse bits byte mirror shift carry",
    r"""
[org 0x100]
jmp start

value: dw 0x00B4
text:  db 'Reversed = $'

start:
    mov ax, [value]
    xor bx, bx
    mov cx, 8
reverse:
    shl bx, 1                   ; make room for the next bit
    shr ax, 1                   ; take the lowest bit into the carry
    adc bx, 0
    loop reverse
    push bx
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("114_bit_swap_nibbles_byte", "Nibbles of a byte exchanged with ROL",
    "swap nibbles byte rol 4",
    r"""
[org 0x100]
jmp start

value: dw 0x003C
text:  db 'Swapped = $'

start:
    mov ax, [value]
    rol al, 4                   ; 3C becomes C3
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("115_bit_swap_bytes_word", "Bytes of a word exchanged",
    "swap bytes word high low xchg ah al",
    r"""
[org 0x100]
jmp start

value: dw 0x1234
text:  db 'Swapped = $'

start:
    mov ax, [value]
    xchg ah, al                 ; 12 34 becomes 34 12
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("116_bit_multiply_ten", "A number multiplied by ten using only shifts",
    "multiply by ten shifts add instead of mul",
    r"""
[org 0x100]
jmp start

value: dw 37
text:  db '37 x 10 = $'

start:
    mov ax, [value]
    mov bx, ax
    shl bx, 3                   ; 8 times
    shl ax, 1                   ; 2 times
    add ax, bx                  ; 8 + 2 = 10 times
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("117_bit_divide_eight", "A number divided by eight using SHR",
    "divide by eight shr shift right",
    r"""
[org 0x100]
jmp start

value: dw 200
text:  db '200 / 8 = $'

start:
    mov ax, [value]
    mov cl, 3
    shr ax, cl                  ; each shift right halves the number
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("118_bit_signed_shift", "SHR and SAR on the same negative number",
    "signed shift sar shr negative number difference",
    r"""
[org 0x100]
jmp start

value: dw 0xFFF0                ; -16 in two's complement
stext: db 'SHR = $'
atext: db '  SAR = $'

start:
    mov ax, [value]
    mov cl, 4
    shr ax, cl                  ; fills with zeros
    push ax
    mov ah, 0x09
    mov dx, stext
    int 0x21
    pop ax
    call print_hex
    mov ah, 0x09
    mov dx, atext
    int 0x21
    mov ax, [value]
    sar ax, cl                  ; keeps the sign, fills with ones
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("119_bit_rotate_left_right", "ROL and ROR moving bits around the ends",
    "rotate left right rol ror bits wrap",
    r"""
[org 0x100]
jmp start

value: dw 0x8001
ltext: db 'ROL 3 = $'
rtext: db '  ROR 2 = $'

start:
    mov ax, [value]
    rol ax, 3
    push ax
    mov ah, 0x09
    mov dx, ltext
    int 0x21
    pop ax
    call print_hex
    ror ax, 2
    push ax
    mov ah, 0x09
    mov dx, rtext
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("120_bit_rotate_through_carry", "RCL pushing the carry flag into the number",
    "rotate through carry rcl stc carry flag bit",
    r"""
[org 0x100]
jmp start

text: db 'AX = $'

start:
    xor ax, ax
    stc                         ; carry = 1 (XOR above cleared it)
    rcl ax, 1                   ; the carry becomes bit 0
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("121_bit_add_32", "Two 32-bit numbers added with ADC",
    "32bit addition adc extended precision add",
    r"""
[org 0x100]
jmp start

a_lo: dw 0x5678
a_hi: dw 0x1234
b_lo: dw 0xFFFF
b_hi: dw 0x0000
r_lo: dw 0
r_hi: dw 0
text: db 'Sum = $'
colon: db ':$'

start:
    mov ax, [a_lo]
    add ax, [b_lo]              ; low halves first
    mov [r_lo], ax
    mov ax, [a_hi]
    adc ax, [b_hi]              ; carry from the low halves
    mov [r_hi], ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [r_hi]
    call print_hex
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov ax, [r_lo]
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("122_bit_sub_32", "Two 32-bit numbers subtracted with SBB",
    "32bit subtraction sbb borrow extended precision subtract",
    r"""
[org 0x100]
jmp start

a_lo: dw 0x5678
a_hi: dw 0x1234
b_lo: dw 0xFFFF
b_hi: dw 0x0000
r_lo: dw 0
r_hi: dw 0
text: db 'Difference = $'
colon: db ':$'

start:
    mov ax, [a_lo]
    sub ax, [b_lo]
    mov [r_lo], ax
    mov ax, [a_hi]
    sbb ax, [b_hi]              ; borrow from the low halves
    mov [r_hi], ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [r_hi]
    call print_hex
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov ax, [r_lo]
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("123_bit_shift_32_left", "A 32-bit number shifted left by one",
    "32bit shift left shl rcl two words",
    r"""
[org 0x100]
jmp start

lo:   dw 0x8000
hi:   dw 0x0001
text: db 'Shifted = $'
colon: db ':$'

start:
    shl word [lo], 1            ; the bit pushed out lands in the carry
    rcl word [hi], 1            ; and is pulled into the high word
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [hi]
    call print_hex
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov ax, [lo]
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("124_bit_shift_32_right", "A 32-bit number shifted right by one",
    "32bit shift right shr rcr two words divide by two",
    r"""
[org 0x100]
jmp start

lo:   dw 0x0000
hi:   dw 0x0003
text: db 'Shifted = $'
colon: db ':$'

start:
    shr word [hi], 1            ; the bit pushed out lands in the carry
    rcr word [lo], 1            ; and is pulled into the low word
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [hi]
    call print_hex
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov ax, [lo]
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("125_bit_multiply_shift_add", "Multiplication by shifting and adding",
    "multiply shift add algorithm without mul",
    r"""
[org 0x100]
jmp start

a:     dw 13
b:     dw 11
text:  db '13 x 11 = $'

start:
    mov bx, [a]                 ; BX is shifted left every round
    mov cx, [b]                 ; CX holds the multiplier bits
    xor dx, dx                  ; DX collects the product
next_bit:
    test cx, 1
    jz skip_add
    add dx, bx
skip_add:
    shl bx, 1
    shr cx, 1
    jnz next_bit
    push dx
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("126_bit_multiply_3_5_9", "Multiplying by 3, 5 and 9 with shifts and adds",
    "multiply by 3 5 9 shifts add small constants",
    r"""
[org 0x100]
jmp start

value: dw 21
text:  db 'x3 x5 x9 = $'
gap:   db ' $'

start:
    mov ah, 0x09
    mov dx, text
    int 0x21

    mov ax, [value]             ; 3x = 2x + x
    mov bx, ax
    shl bx, 1
    add bx, ax
    mov ax, bx
    call print_num
    mov ah, 0x09
    mov dx, gap
    int 0x21

    mov ax, [value]             ; 5x = 4x + x
    mov bx, ax
    mov cl, 2
    shl bx, cl
    add bx, ax
    mov ax, bx
    call print_num
    mov ah, 0x09
    mov dx, gap
    int 0x21

    mov ax, [value]             ; 9x = 8x + x
    mov bx, ax
    mov cl, 3
    shl bx, cl
    add bx, ax
    mov ax, bx
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("127_bit_parity", "Parity of a byte worked out from its one bits",
    "parity even odd count bits jp",
    r"""
[org 0x100]
jmp start

value: dw 0x00B7
even:  db 'Even parity$'
odd:   db 'Odd parity$'

start:
    mov ax, [value]
    xor cx, cx
    mov dx, 16
count:
    shr ax, 1
    adc cx, 0
    dec dx
    jnz count
    test cx, 1                  ; odd number of ones means odd parity
    jnz is_odd
    mov dx, even
    jmp show
is_odd:
    mov dx, odd
show:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("128_bit_even_odd", "TEST used to tell an even number from an odd one",
    "even odd test lowest bit number",
    r"""
[org 0x100]
jmp start

value: dw 0x2A
even:  db 'Even$'
odd:   db 'Odd$'

start:
    mov ax, [value]
    test ax, 1                  ; only the lowest bit matters
    jnz is_odd
    mov dx, even
    jmp show
is_odd:
    mov dx, odd
show:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
""")

add("129_bit_pack_nibbles", "Two nibbles packed into one byte",
    "pack nibbles into byte shl or combine",
    r"""
[org 0x100]
jmp start

high: dw 0x000A
low:  dw 0x0005
text: db 'Packed = $'

start:
    mov ax, [high]
    mov cl, 4
    shl ax, cl                  ; high nibble moves to the top
    or ax, [low]                ; low nibble fills the bottom
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("130_bit_unpack_nibbles", "A byte split back into its two nibbles",
    "unpack nibbles byte high low split",
    r"""
[org 0x100]
jmp start

value: dw 0x00A5
htext: db 'High = $'
ltext: db '  Low = $'

start:
    mov ax, [value]
    mov bx, ax
    mov cl, 4
    shr ax, cl                  ; AX = high nibble
    and bx, 0x0F                ; BX = low nibble
    push bx
    push ax
    mov ah, 0x09
    mov dx, htext
    int 0x21
    pop ax
    call print_digit
    mov ah, 0x09
    mov dx, ltext
    int 0x21
    pop ax
    call print_digit
    mov ax, 0x4C00
    int 0x21

print_digit:                     ; AL = 0..15, printed as one hex digit
    mov dl, al
    add dl, '0'
    cmp dl, '9'
    jbe digit_show
    add dl, 7
digit_show:
    mov ah, 0x02
    int 0x21
    ret
""")

add("131_bit_bcd_to_binary", "Packed BCD turned into a plain binary number",
    "bcd to binary conversion unpacked decimal",
    r"""
[org 0x100]
jmp start

bcd:  dw 0x0027                 ; 27 in packed BCD
text: db 'Binary = $'

start:
    mov al, 0x27
    mov ah, al
    and ah, 0x0F                ; AH = the units digit
    mov dl, ah                  ; keep it, MUL is about to overwrite AH
    shr al, 4                   ; AL = the tens digit
    mov bl, 10
    mul bl                      ; AX = tens * 10
    add al, dl                  ; plus the units
    xor ah, ah
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("132_bit_binary_to_bcd", "A binary number turned into packed BCD",
    "binary to bcd conversion divide by ten packed",
    r"""
[org 0x100]
jmp start

value: dw 27
text:  db 'Packed BCD = $'

start:
    mov ax, [value]
    mov bl, 10
    div bl                      ; AL = tens, AH = units
    mov cl, 4
    shl al, cl                  ; tens move to the top nibble
    or al, ah                   ; units go in the bottom nibble
    xor ah, ah
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21
""" + HEX)

add("133_bit_shift_by_cl", "One shifted by every count from 0 to 4",
    "shift by cl count shl variable number",
    r"""
[org 0x100]
jmp start

text: db 'One shifted by CL = $'
gap:  db ' $'

start:
    mov ah, 0x09
    mov dx, text
    int 0x21
    xor cl, cl                  ; CL = the shift count
next_shift:
    mov ax, 1
    shl ax, cl                  ; 1 shifted left by CL
    push cx
    call print_num
    mov ah, 0x09
    mov dx, gap
    int 0x21
    pop cx
    inc cl
    cmp cl, 5
    jb next_shift
    mov ax, 0x4C00
    int 0x21
""" + PRINT)

add("134_bit_count_array", "One bits counted across a whole array of bytes",
    "count one bits array bytes total",
    r"""
[org 0x100]
jmp start

data:  db 0x0F, 0xF0, 0xAA
count: dw 3
text:  db 'Total one bits = $'

start:
    mov si, data
    mov cx, [count]
    xor bx, bx                  ; BX = running total
byte_loop:
    mov al, [si]
    xor dx, dx
bit_loop:
    test al, al
    jz byte_done
    shr al, 1
    adc dx, 0
    jmp bit_loop
byte_done:
    add bx, dx
    inc si
    loop byte_loop
    push bx
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21
""" + PRINT)


def write_programs():
    os.makedirs(TARGET, exist_ok=True)
    written = []
    for number, (slug, title, keywords, body) in enumerate(PROGRAMS, start=1):
        path = os.path.join(TARGET, "%s.asm" % slug)
        header = ("; KEYWORDS: %s\n"
                  "; Task   : %s\n"
                  "; Build  : nasm -f bin %s.asm -o %s.com\n"
                  "; Run    : %s.com\n"
                  % (keywords, title, slug, slug, slug))
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(header + body + "\n")
        written.append(path)
    return written


def main():
    files = write_programs()
    print("assembly programs written: %d" % len(files))
    print("folder: %s" % TARGET)


if __name__ == "__main__":
    main()
