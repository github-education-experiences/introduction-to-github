; KEYWORDS: hardware keyboard flags bios data area 0040 shift ctrl alt
; Task   : Keyboard shift flags read from the BIOS data area
; Build  : nasm -f bin 098_hardware_keyboard_flags.asm -o 098_hardware_keyboard_flags.com
; Run    : 098_hardware_keyboard_flags.com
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
