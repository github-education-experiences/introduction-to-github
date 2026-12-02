; KEYWORDS: bubble sort roll number digits array ascending memory dump before after 8086 assembly dosbox
; Program : bubble sort an array of roll-number digits and print the array before
;           and after sorting. This is the assignment pattern "num4: db 8,4,5,6,8,5".
; Build   : nasm -f bin bubble_digits.asm -o digits.com
; Run     : DOSBox -> digits.com
; Expected output:
;   Before: 8 4 5 6 8 5
;   After : 4 5 5 6 8 8

org 100h

section .data
digits      db 8, 4, 5, 6, 8, 5
count       dw 6
beforemsg   db "Before: $"
aftermsg    db 13, 10, "After : $"
newline     db 13, 10, "$"

section .text
start:
    mov ah, 09h
    mov dx, beforemsg
    int 21h
    call print_array

    call bubble_sort

    mov ah, 09h
    mov dx, aftermsg
    int 21h
    call print_array

    mov ah, 09h
    mov dx, newline
    int 21h

    mov ah, 08h
    int 21h
    mov ax, 4C00h
    int 21h

; bubble sort: outer pass count = n-1, inner compares neighbours and swaps
bubble_sort:
    push ax
    push bx
    push cx
    push dx
    push si

    mov cx, [count]
    dec cx                  ; passes = n - 1
outer_pass:
    cmp cx, 0
    je sorted
    mov si, 0
    mov dx, cx              ; inner limit = passes remaining
inner_pass:
    cmp dx, 0
    je next_pass
    mov al, [digits + si]
    mov bl, [digits + si + 1]
    cmp al, bl
    jbe no_swap
    mov [digits + si], bl
    mov [digits + si + 1], al
no_swap:
    inc si
    dec dx
    jmp inner_pass
next_pass:
    dec cx
    jmp outer_pass

sorted:
    pop si
    pop dx
    pop cx
    pop bx
    pop ax
    ret

print_array:
    push ax
    push bx
    push cx
    push dx
    push si
    mov cx, [count]
    mov si, 0
print_loop:
    mov al, [digits + si]
    xor ah, ah
    call print_number
    mov ah, 02h
    mov dl, ' '
    int 21h
    inc si
    loop print_loop
    pop si
    pop dx
    pop cx
    pop bx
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
