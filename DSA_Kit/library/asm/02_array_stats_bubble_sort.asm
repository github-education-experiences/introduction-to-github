; KEYWORDS: 8086 assembly coal dosbox array sum max min average bubble sort ascending descending multi digit
; Program : read N numbers, print sum, minimum, maximum, average, then bubble sort
;           ascending and descending.
; Build   : masm/tasm -> array.asm, link16 array.obj
; Run     : DOSBox -> array.exe
; Expected output:
;   How many numbers (1-20): 5
;   Enter number: 9
;   Enter number: 3
;   Enter number: 7
;   Enter number: 1
;   Enter number: 5
;   Sum     : 25
;   Minimum : 1
;   Maximum : 9
;   Average : 5
;   Ascending  : 1 3 5 7 9
;   Descending : 9 7 5 3 1
.model small
.stack 100h

.data
    countmsg db 0dh, 0ah, 'How many numbers (1-20): $'
    entermsg db 0dh, 0ah, 'Enter number: $'
    summsg   db 0dh, 0ah, 'Sum     : $'
    minmsg   db 0dh, 0ah, 'Minimum : $'
    maxmsg   db 0dh, 0ah, 'Maximum : $'
    avgmsg   db 0dh, 0ah, 'Average : $'
    ascmsg   db 0dh, 0ah, 'Ascending  : $'
    descmsg  db 0dh, 0ah, 'Descending : $'
    endmsg   db 0dh, 0ah, 'Press any key to exit...$'
    crlf     db 0dh, 0ah, '$'
    spacech  db ' $'
    count    dw 0
    numbers  dw 20 dup(0)

.code
main proc
    mov ax, @data
    mov ds, ax

    mov dx, offset countmsg
    mov ah, 09h
    int 21h
    call read_num
    mov count, ax
    cmp ax, 0
    jne start_input
    mov ax, 1
    mov count, ax
start_input:
    mov cx, count
    mov si, offset numbers
input_loop:
    push cx
    push si
    mov dx, offset entermsg
    mov ah, 09h
    int 21h
    call read_num
    pop si
    pop cx
    mov [si], ax
    add si, 2
    loop input_loop

    call show_stats
    call bubble_sort_asc
    mov dx, offset ascmsg
    mov ah, 09h
    int 21h
    call print_array
    call print_descending

    mov dx, offset endmsg
    mov ah, 09h
    int 21h
    mov ah, 01h
    int 21h

    mov ax, 4c00h
    int 21h
main endp

show_stats proc
    mov si, offset numbers
    mov cx, count
    xor di, di
stats_loop:
    mov ax, [si]
    add di, ax
    add si, 2
    loop stats_loop

    mov dx, offset summsg
    mov ah, 09h
    int 21h
    mov ax, di
    call print_num

    mov si, offset numbers
    mov cx, count
    mov bx, [si]
    mov dx, [si]
    add si, 2
    dec cx
    jz min_done
find_min:
    mov ax, [si]
    cmp ax, bx
    jae min_skip
    mov bx, ax
min_skip:
    add si, 2
    loop find_min
min_done:
    mov dx, offset minmsg
    mov ah, 09h
    int 21h
    mov ax, bx
    call print_num

    mov si, offset numbers
    mov cx, count
    mov bx, [si]
    add si, 2
    dec cx
    jz max_done
find_max:
    mov ax, [si]
    cmp ax, bx
    jbe max_skip
    mov bx, ax
max_skip:
    add si, 2
    loop find_max
max_done:
    mov dx, offset maxmsg
    mov ah, 09h
    int 21h
    mov ax, bx
    call print_num

    mov ax, di
    xor dx, dx
    mov cx, count
    cmp cx, 0
    jne avg_calc
    mov cx, 1
avg_calc:
    div cx
    mov dx, offset avgmsg
    mov ah, 09h
    int 21h
    call print_num
    ret
show_stats endp

bubble_sort_asc proc
    mov cx, count
    cmp cx, 1
    jbe sort_done
    dec cx
outer_pass:
    mov dx, cx
    mov si, offset numbers
inner_pass:
    mov ax, [si]
    mov bx, [si+2]
    cmp ax, bx
    jle no_swap
    mov [si], bx
    mov [si+2], ax
no_swap:
    add si, 2
    dec dx
    jnz inner_pass
    loop outer_pass
sort_done:
    ret
bubble_sort_asc endp

print_array proc
    mov si, offset numbers
    mov cx, count
print_values:
    push cx
    push si
    mov ax, [si]
    call print_num
    mov dx, offset spacech
    mov ah, 09h
    int 21h
    pop si
    pop cx
    add si, 2
    loop print_values
    ret
print_array endp

print_descending proc
    mov dx, offset descmsg
    mov ah, 09h
    int 21h
    mov cx, count
    mov si, offset numbers
    mov bx, cx
    dec bx
    shl bx, 1
    add si, bx
print_back:
    push cx
    push si
    mov ax, [si]
    call print_num
    mov dx, offset spacech
    mov ah, 09h
    int 21h
    pop si
    pop cx
    sub si, 2
    loop print_back
    ret
print_descending endp

read_num proc
    push bx
    push cx
    push dx
    xor bx, bx
read_char:
    mov ah, 01h
    int 21h
    cmp al, 0dh
    je read_end
    cmp al, '0'
    jb read_next
    cmp al, '9'
    ja read_next
    sub al, 30h
    xor ah, ah
    mov cx, ax
    mov ax, bx
    mov dx, 10
    mul dx
    add ax, cx
    mov bx, ax
read_next:
    jmp read_char
read_end:
    mov ax, bx
    pop dx
    pop cx
    pop bx
    ret
read_num endp

print_num proc
    push ax
    push bx
    push cx
    push dx
    cmp ax, 0
    jne print_start
    mov dl, '0'
    mov ah, 02h
    int 21h
    jmp print_exit
print_start:
    xor cx, cx
    mov bx, 10
print_divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    cmp ax, 0
    jne print_divide
print_digits:
    pop dx
    add dl, 30h
    mov ah, 02h
    int 21h
    loop print_digits
print_exit:
    pop dx
    pop cx
    pop bx
    pop ax
    ret
print_num endp

end main
