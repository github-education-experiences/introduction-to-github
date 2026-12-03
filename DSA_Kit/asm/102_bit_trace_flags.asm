; KEYWORDS: trace carry flag adc cmc xor shr rcr sequence
; Task   : Carry, ADC, CMC, XOR, SHR and RCR in one sequence
; Build  : nasm -f bin 102_bit_trace_flags.asm -o 102_bit_trace_flags.com
; Run    : 102_bit_trace_flags.com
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
