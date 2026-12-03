; KEYWORDS: binary search sorted array middle divide
; Task   : Binary search in a sorted array
; Build  : nasm -f bin 080_search_binary.asm -o 080_search_binary.com
; Run    : 080_search_binary.com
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
