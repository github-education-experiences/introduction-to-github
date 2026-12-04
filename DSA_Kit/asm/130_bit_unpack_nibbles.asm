; KEYWORDS: unpack nibbles byte high low split
; Task   : A byte split back into its two nibbles
; Build  : nasm -f bin 130_bit_unpack_nibbles.asm -o 130_bit_unpack_nibbles.com
; Run    : 130_bit_unpack_nibbles.com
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
