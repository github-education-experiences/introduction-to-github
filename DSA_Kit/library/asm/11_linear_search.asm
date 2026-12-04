; KEYWORDS: linear search array 8086 assembly dosbox find element index sequential scan
; Program : search for a value inside a byte array and print its index.
; Build   : nasm -f bin linear_search.asm -o lsearch.com
; Run     : DOSBox -> lsearch.com
; Expected output:
;   Searching for 8
;   Found at index 4
;   Searching for 99
;   Not found

org 100h

section .data
numbers     db 3, 7, 1, 9, 8, 2
count       dw 6
firstmsg    db "Searching for 8", 13, 10, "$"
secondmsg   db 13, 10, "Searching for 99", 13, 10, "$"
foundmsg    db "Found at index $"
notfoundmsg db "Not found", 13, 10, "$"
newline     db 13, 10, "$"

section .text
start:
    mov ah, 09h
    mov dx, firstmsg
    int 21h
    mov al, 8
    call search
    cmp bx, 0FFFFh
    je .not_found_one
    mov ah, 09h
    mov dx, foundmsg
    int 21h
    mov ax, bx
    call print_number
    mov ah, 09h
    mov dx, newline
    int 21h
    jmp .second
.not_found_one:
    mov ah, 09h
    mov dx, notfoundmsg
    int 21h

.second:
    mov ah, 09h
    mov dx, secondmsg
    int 21h
    mov al, 99
    call search
    cmp bx, 0FFFFh
    je .not_found_two
    mov ah, 09h
    mov dx, foundmsg
    int 21h
    mov ax, bx
    call print_number
    mov ah, 09h
    mov dx, newline
    int 21h
    jmp .done
.not_found_two:
    mov ah, 09h
    mov dx, notfoundmsg
    int 21h

.done:
    mov ah, 08h
    int 21h
    mov ax, 4C00h
    int 21h

; search : AL = value, result index in BX (FFFFh if absent)
search:
    push ax
    push cx
    push si
    xor bx, bx
    xor cx, cx
    mov si, 0
.loop:
    cmp cx, [count]
    jae .absent
    cmp [numbers + si], al
    je .found
    inc si
    inc cx
    jmp .loop
.found:
    mov bx, cx
    jmp .done
.absent:
    mov bx, 0FFFFh
.done:
    pop si
    pop cx
    pop ax
    ret

print_number:
    push ax
    push bx
    push cx
    push dx
    mov cx, 0
    mov bx, 10
.divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz .divide
.print:
    pop dx
    add dl, '0'
    mov ah, 02h
    int 21h
    loop .print
    pop dx
    pop cx
    pop bx
    pop ax
    ret
