; KEYWORDS: selection sort array minimum swap sort
; Task   : Selection sort of a word array
; Build  : nasm -f bin 078_sort_selection.asm -o 078_sort_selection.com
; Run    : 078_sort_selection.com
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
