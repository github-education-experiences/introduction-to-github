; KEYWORDS: count one bits complement equal number least significant xor
; Task   : Count the one bits in BX, complement that many low bits of AX
; Build  : nasm -f bin 104_bit_count_complement.asm -o 104_bit_count_complement.com
; Run    : 104_bit_count_complement.com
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
